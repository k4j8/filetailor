"""Variable precedence with and without a file-specific selection."""

from unittest import TestCase

from filetailor.helpers.get_key_list import main


class VariablePrecedence(TestCase):
    def test_yaml_device_value_wins_without_selection(self):
        defaults = {'yaml_only': {'NAME': 'default', 'EXTRA': 'fallback'}}
        device = {'yaml_only': {'NAME': 'device'}}
        self.assertEqual(main(defaults, device, {'path': 'NAME'}, 'yaml'),
                         {'NAME': 'device', 'EXTRA': 'fallback'})

    def test_file_device_value_wins_without_selection(self):
        defaults = {'file_only': {'NAME': 'default'}}
        device = {'file_only': {'NAME': 'device'}}
        self.assertEqual(main(defaults, device, None, 'file'),
                         {'NAME': 'device'})

    def test_selection_still_filters_keys(self):
        defaults = {'yaml_only': {'NAME': 'default', 'EXTRA': 'fallback'}}
        device = {'yaml_only': {'NAME': 'device'}}
        self.assertEqual(main(defaults, device, {'vars': ['NAME']}, 'yaml'),
                         {'NAME': 'device'})
        self.assertEqual(main(defaults, device, {'vars': []}, 'yaml'), {})
