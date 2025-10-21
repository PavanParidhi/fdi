from django.http import HttpResponse
from django.template.loader import render_to_string

def test_static_view(request):
    """Test view to check static file serving"""
    html_content = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Static Files Test</title>
        <link rel="stylesheet" href="/static/css/Question_Style.css">
        <style>
            body { font-family: Arial, sans-serif; margin: 20px; }
            .test-section { margin: 20px 0; padding: 10px; border: 1px solid #ccc; }
        </style>
    </head>
    <body>
        <h1>Static Files Test Page</h1>
        <div class="test-section">
            <h2>CSS Test</h2>
            <p>If CSS is loading, this text should be styled according to Question_Style.css</p>
            <button class="test-button">Test Button</button>
        </div>
        
        <div class="test-section">
            <h2>JavaScript Test</h2>
            <button onclick="testJS()">Test JavaScript</button>
            <p id="js-result"></p>
        </div>
        
        <div class="test-section">
            <h2>Direct Links</h2>
            <p><a href="/static/css/Question_Style.css" target="_blank">Direct CSS Link</a></p>
            <p><a href="/static/js/Question_Script.js" target="_blank">Direct JS Link</a></p>
        </div>
        
        <script src="/static/js/Question_Script.js"></script>
        <script>
            function testJS() {
                document.getElementById('js-result').innerHTML = 'JavaScript is working!';
            }
        </script>
    </body>
    </html>
    """
    return HttpResponse(html_content)
