from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def getTbale():
    result = ""
    result += "<table><tr><th>*</th>\n"
    for i in range (1,10):
        result += f"<th>{i}</th>\n"

    for i in range(9):
        result += f"<tr>\n"
        result += f"<td>{i}</td>\n"
        for j in range(9):
            result += f"<th>{j*i}</th>\n"
        result += f"</tr>\n"

    result += "</table></tr>"
    return result

def mainPage(request):
    cont = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Title</title>
</head>
<body>
    {getTbale()}
</body>
</html>"""

    return HttpResponse(cont, content_type="text/html")
