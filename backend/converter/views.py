from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(["POST"])
def convert(request):
    value = float(request.data.get("value"))
    from_unit = request.data.get("from")
    to_unit = request.data.get("to")

    conversions = {
        ("km", "mile"): 0.621371,
        ("mile", "km"): 1.60934,
        ("m", "cm"): 100,
        ("cm", "m"): 0.01,
    }

    if (from_unit, to_unit) in conversions:
        result = value * conversions[(from_unit, to_unit)]
    else:
        result = value

    return Response({"result": result})
