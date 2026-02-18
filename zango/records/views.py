from django.http import HttpResponse
from django.middleware.csrf import get_token
from .models import TextRecord

def home(request):
    return HttpResponse("""
    <h1>Welcome to Zango!</h1>
    <p>Django is successfully installed and running.</p>
    <h2>Available Endpoints:</h2>
    <ul>
        <li><a href="/add/">/add/</a> - Add a new record (form)</li>
        <li><a href="/show/">/show/</a> - View all records</li>
        <li><a href="/admin/">/admin/</a> - Admin interface</li>
    </ul>
    """)

def add_record(request):
    if request.method == 'POST':
        text = request.POST.get('text', '')
        if text:
            TextRecord.objects.create(content=text)
            return HttpResponse(f"""
            <h1>Success!</h1>
            <p>Record added: {text}</p>
            <a href="/add/">Add another record</a> | 
            <a href="/show/">View all records</a> | 
            <a href="/">Home</a>
            """)
    
    # GET request - show the form
    csrf_token = get_token(request)
    return HttpResponse(f"""
    <h1>Add New Record</h1>
    <form method="post">
        <input type="hidden" name="csrfmiddlewaretoken" value="{csrf_token}">
        <label for="text">Enter your text:</label><br><br>
        <textarea id="text" name="text" rows="4" cols="50" required></textarea><br><br>
        <button type="submit">Add Record</button>
    </form>
    <br>
    <a href="/">Back to Home</a> | <a href="/show/">View All Records</a>
    """)

def show_records(request):
    records = TextRecord.objects.all().order_by('-created_at')
    if not records:
        return HttpResponse("No records found.")
    
    response = "<h1>All Records</h1><ul>"
    for record in records:
        response += f"<li>{record.created_at}: {record.content}</li>"
    response += "</ul>"
    return HttpResponse(response)
