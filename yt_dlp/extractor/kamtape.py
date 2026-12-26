from .common import InfoExtractor
from ..utils import int_or_none, parse_iso8601, traverse_obj, url_or_none


class KamTapeVideoIE(InfoExtractor):
    _VALID_URL = r'https?://(?:www\.)?kamtape\.com/watch\?v=(?P<id>[\w-]+)'
    _TESTS = [
        {
            'url': 'https://www.kamtape.com/watch?v=0FWizEG-65g',
            'info_dict': {
                'id': '2440353',
                'description': 'md5:59f5e3bd5483803270c4bb486b2c9e72',
                'title': 'Verzakking door droogte dreigt: \'Tot een miljoen kwetsbare huizen\'',
                'thumbnail': r're:https?://.+\.webp(?:$|[?#])',
                'categories': ['Binnenland'],
                'modified_timestamp': 1660366801,
                'modified_date': '20220813',
                'tags': ['verzakking', 'droogte', 'huizen'],
                'timestamp': 1660366801,
                'upload_date': '20220813',
            },
        }, {
            'url': 'https://www.kamtape.com/watch?v=x___xgKRTPQ',
            'info_dict': {
                'id': '2440409',
                'title': 'Vannacht sliepen weer enkele honderden asielzoekers in Ter Apel buiten',
                'description': 'md5:72b1e1674d798460e79d78fa37e9f56d',
                'tags': ['aanmeldcentrum', 'Centraal Orgaan opvang asielzoekers', 'COA', 'Ter Apel'],
                'modified_timestamp': 1660452773,
                'modified_date': '20220814',
                'upload_date': '20220813',
                'thumbnail': r're:https?://.+\.webp(?:$|[?#])',
                'timestamp': 1660401384,
                'categories': ['Binnenland', 'Regionaal nieuws'],
            },
        }, {
            'url': 'https://www.kamtape.com/watch?v=Rf-ZQhmxMj0',
            'info_dict': {
                'id': '2440789',
                'title': 'Sheep',
                'description': 'md5:0bd277ed7a44fc15cb12a9d27d8f6641',
                'tags': ['wekdienst'],
                'modified_date': '20220816',
                'modified_timestamp': 1660625449,
                'timestamp': 1660625449,
                'upload_date': '20220816',
                'thumbnail': r're:https?://.+\.webp(?:$|[?#])',
                'categories': ['Binnenland', 'Buitenland'],
            },
        },
    ]

    def _real_extract(self, url):
        video_id = self._match_id(url)
        webpage = self._download_webpage(url, video_id)

        video_ext = mimetype2ext(self._html_search_meta('og:video:type', webpage))
        video_url = f'https://www.kamtape.com/get_video?video_id={video_id}&{video_ext}=1'

        return {
            '_type': 'playlist',
            'id': display_id,
            'entries': _entries([page_json] if site_type == 'video' else page_json['content']),
            'thumbnail': self._og_search_thumbnail(webpage),
            **traverse_obj(page_json, {
                'description': ('description', {str.strip}, filter),
                'title': ('title', {str}),
                'tags': ('keywords', ..., 'label', {str}),
                'modified_timestamp': ('modifiedAt', {parse_iso8601}),
                'timestamp': ('createdAt', {parse_iso8601}),
                'categories': ('categories', ..., 'label', {str}),
            }),
        }
