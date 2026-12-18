"""Keep public and machine-readable article credit aligned."""
import unittest

from articles import render_articles


class ArticleBylineTest(unittest.TestCase):
    def test_old_author_defaults_and_current_credit_are_consistent(self):
        base = {
            'status': 'published', 'published_on': '2026-10-27',
            'title': 'A guide', 'summary': 'A guide summary',
            'sections': [('Planning', ['Bring your appointment details.'])],
            'sources': []
        }
        entries = [
            dict(base, slug='old-default'),
            dict(base, slug='old-credit', author='Robert',
                 publisher='Primetime Medical Transportation'),
            dict(base, slug='current-credit', author='Jeremy Nwokorie',
                 publisher='Primetime Medical Transportation')
        ]
        pages = {}
        paths = render_articles(entries,
                                lambda title, summary, path, body: '<head></head>' + body,
                                pages.__setitem__)
        self.assertEqual(pages['/articles/'].count('Written by Jeremy Nwokorie'), len(entries))
        for entry in entries:
            path = '/articles/' + entry['slug'] + '/'
            self.assertIn(path, paths)
            html = pages[path]
            self.assertEqual(html.count('Written by Jeremy Nwokorie'), 1)
            self.assertNotIn('Published by Robert', html)
            self.assertIn('itemprop="author" itemscope itemtype="https://schema.org/Person"><meta itemprop="name" content="Jeremy Nwokorie">', html)
            self.assertIn('itemprop="publisher" itemscope itemtype="https://schema.org/Organization"><meta itemprop="name" content="Primetime Medical Transportation">', html)
            self.assertIn('datetime="2026-10-27"', html)
            self.assertIn('Bring your appointment details.', html)
