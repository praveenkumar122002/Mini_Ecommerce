from django.template.loader import render_to_string
from django.http import HttpResponse
from xhtml2pdf import pisa
from io import BytesIO

def render_order_pdf(order):
    html = render_to_string("orders/receipt.html", {"order": order})
    result = BytesIO()
    pisa.CreatePDF(src=html, dest=result, encoding="utf-8")
    return HttpResponse(result.getvalue(), content_type="application/pdf")
