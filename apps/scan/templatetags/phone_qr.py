import base64

from django import template

from apps.assets.barcode_utils import generate_qr_image
from apps.scan.phone_link import phone_scan_url

register = template.Library()


@register.inclusion_tag("scan/_phone_qr.html", takes_context=True)
def phone_qr_button(context, path):
    request = context["request"]
    url = phone_scan_url(request, path)
    image = ""
    if url:
        image = base64.b64encode(generate_qr_image(url).getvalue()).decode("ascii")
    return {"phone_url": url, "qr_image": image}
