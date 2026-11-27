"""Offline regression tests; no hosting requests, servers, or visitor data."""
import contextlib
import io
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

import build
import deploy

ROOT = Path(__file__).resolve().parent


class OriginTests(unittest.TestCase):
    def test_normalization(self):
        self.assertEqual(build.normalize_https_origin('https://SITE.netlify.app:443/'), 'https://site.netlify.app')

    def test_invalid_origins(self):
        for url in ('https://site.netlify.app:8443', 'https://site.netlify.app:not-a-port', 'http://site.netlify.app', 'https://user:pass@site.netlify.app', 'https://site.netlify.app/path', 'https://site.netlify.app?x=1'):
            with self.subTest(url=url), self.assertRaises(ValueError):
                build.normalize_https_origin(url)


class RenderingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.content = {lang: json.loads((ROOT / 'content' / f'{lang}.json').read_text()) for lang in build.LANGUAGES}
        cls.sources = json.loads((ROOT / 'content/sources.json').read_text())
        cls.certificates = json.loads((ROOT / 'certificates.js').read_text().split('window.arsopiCertificates = ', 1)[1].strip().removesuffix(';'))

    def test_pretty_url_alias(self):
        markup = build.make_alias('pt/certificados/')
        self.assertIn('src="/legacy.js"', markup)
        self.assertIn('href="/pt/certificados/"', markup)

    def test_all_languages_have_one_lower_cta_and_no_header_cta(self):
        from bs4 import BeautifulSoup
        site = build.Site(self.content, self.sources, self.certificates, {'mode': 'preview', 'base_url': ''})
        for lang in build.LANGUAGES:
            with self.subTest(language=lang):
                markup = site.page('home', lang)
                page = BeautifulSoup(markup, 'html.parser')
                self.assertEqual(len(page.select('#qualidade .button-certificate')), 1)
                self.assertFalse(page.select('header .button-certificate'))
                self.assertTrue(page.select_one('.menu-toggle').has_attr('hidden'))
                self.assertFalse(page.select_one('#mobile-menu').has_attr('hidden'))
                runtime = json.loads(page.select_one('#site-data').string)
                self.assertIn('historia', runtime['legacyPaths'])
                self.assertIn('contactos', runtime['legacyPaths'])

    def test_production_seo_in_memory_only(self):
        from bs4 import BeautifulSoup
        site = build.Site(self.content, self.sources, self.certificates, {'mode': 'production', 'base_url': 'https://seo-test.invalid'})
        for key in build.ROUTES:
            if key == '404': continue
            canonicals = {lang: 'https://seo-test.invalid/' + build.route(lang, key) for lang in build.LANGUAGES}
            for lang in build.LANGUAGES:
                with self.subTest(page=key, language=lang):
                    soup = BeautifulSoup(site.page(key, lang), 'html.parser')
                    links = {link['hreflang']: link['href'] for link in soup.select('link[rel=alternate][hreflang]')}
                    self.assertEqual(links, {**canonicals, 'x-default': canonicals['pt']})
                    self.assertEqual(soup.select_one('link[rel=canonical]')['href'], canonicals[lang])
                    self.assertNotIn('noindex', soup.select_one('meta[name=robots]')['content'])
                    for script in soup.select('script[type="application/ld+json"]'):
                        json.loads(script.string)


class DeploymentTests(unittest.TestCase):
    def run_mocked_deploy(self, published_id):
        site_id = '00000000-0000-0000-0000-000000000001'
        initial = {'ssl_url': 'https://site.netlify.app', 'published_deploy': {'id': 'previous'}}
        final = {'ssl_url': 'https://site.netlify.app', 'published_deploy': {'id': published_id}}
        calls = []
        def fake_request(path, token, body=None, content_type=None):
            calls.append(path)
            if path.endswith('/deploys'):
                return {'id': 'new-deploy', 'state': 'ready'}
            return initial if len(calls) == 1 else final
        output = io.StringIO()
        with patch.object(sys, 'argv', ['deploy.py', '--publish']), patch.dict('os.environ', {'NETLIFY_AUTH_TOKEN': 'unit-test-placeholder', 'NETLIFY_SITE_ID': site_id}), patch.object(deploy, 'request_api', side_effect=fake_request), patch.object(deploy.subprocess, 'run'), patch.object(deploy, 'make_package'), patch.object(Path, 'read_bytes', return_value=b'unit-test-zip'), patch.object(Path, 'write_text') as write, contextlib.redirect_stdout(output):
            if published_id != 'new-deploy':
                with self.assertRaisesRegex(SystemExit, 'not confirmed'):
                    deploy.main()
            else:
                deploy.main()
            result = json.loads(write.call_args[0][0])
        return result, output.getvalue(), calls

    def test_ready_but_locked_is_not_published(self):
        result, text, calls = self.run_mocked_deploy('previous')
        self.assertEqual(result['state'], 'ready-not-confirmed-published')
        self.assertNotIn('Production deploy confirmed', text)
        self.assertEqual(len(calls), 3)

    def test_ready_and_published_is_confirmed(self):
        result, text, calls = self.run_mocked_deploy('new-deploy')
        self.assertEqual(result['state'], 'published')
        self.assertIn('Production deploy confirmed', text)
        self.assertEqual(len(calls), 3)


if __name__ == '__main__':
    unittest.main()
