from django.contrib.auth import get_user_model
from django.test import TestCase, override_settings
from django.urls import reverse
from unittest.mock import patch

User = get_user_model()

TEST_STORAGES = {
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {"BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage"},
}


@override_settings(STORAGES=TEST_STORAGES)
class PhoneQrTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="staff", password="x", role=User.Role.STAFF)
        self.client.force_login(self.user)

    @patch("apps.scan.phone_link.lan_ipv4_addresses", return_value=["192.168.30.73"])
    def test_scan_pages_show_a_phone_qr_for_the_scan_page(self, _addresses):
        start = self.client.get(reverse("scan:start"))
        self.assertContains(start, "Phone QR")
        self.assertContains(start, "http://192.168.30.73/scan/")

        self.client.post(
            reverse("scan:start"),
            {"site_name": "__new__", "new_site_name": "HQ"},
        )
        home = self.client.get(reverse("scan:home"))
        self.assertContains(home, "Phone QR")
        self.assertContains(home, "http://192.168.30.73/scan/")
        self.assertNotContains(home, "http://192.168.30.73/scan/batch/")

    @patch("apps.scan.phone_link.lan_ipv4_addresses", return_value=["192.168.30.73"])
    def test_batch_pages_show_a_phone_qr_for_batch_scan(self, _addresses):
        start = self.client.get(reverse("scan:batch_start"))
        self.assertContains(start, "Phone QR")
        self.assertContains(start, "http://192.168.30.73/scan/batch/")

        self.client.post(
            reverse("scan:batch_start"),
            {
                "site_name": "__new__",
                "new_site_name": "HQ",
                "product_name": "__new__",
                "new_product_name": "AP",
            },
        )
        home = self.client.get(reverse("scan:batch_home"))
        self.assertContains(home, "Phone QR")
        self.assertContains(home, "http://192.168.30.73/scan/batch/")
        self.assertContains(home, "data:image/png;base64,")
