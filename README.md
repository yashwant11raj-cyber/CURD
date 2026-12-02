# EX.No: 03 DEVELOP A DJANGO-BASED CRUD APPLICATION

## Date: 03/11/2026

## AIM

To develop a Django-based web application that performs CRUD (Create, Read, Update, and Delete) operations on student records.

## ALGORITHM

1. Create a Django project and an application.
2. Define the `Student` model with the required fields (Name and Email).
3. Run migrations to create the database table.
4. Configure URL routing for Home, Add, Update, and Delete operations.
5. Create the `home()` view to retrieve and display all student records.
6. Create the `add()` view to insert a new student record into the database.
7. Create the `update()` view to modify an existing student record using its ID.
8. Create the `delete()` view to remove a student record using its ID.
9. Design the HTML page with separate forms/buttons for Add, View, Update, and Delete operations.
10. Run the Django development server and perform all CRUD operations through the web browser.

## PROGRAM

settings.py

```
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'app',
]
```

templates\new.html

```
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Calculate churn rate</title>
  </head>
  <body>
    <form method="POST">
      {% csrf_token %}
      <h1>Churn Rate Calculation</h1>
      <label>Customer at Start:</label>
      <input type="number" name="sc" /><br /><br />

      <label>Customer lost:</label>
      <input type="number" name="lc" /><br /><br />
      <button>Calculate</button>
      <h3>Start Value : {{ sv }}</h3>
      <h3>Lost Value : {{ lv }}</h3>
      <h3>Churn Rate : {{ cr }}</h3>
    </form>
  </body>
</html>
```

views.py

```
from django.shortcuts import render

def churn(request):
    if request.method == 'POST':
        start = int(request.POST.get('sc'))
        lost = int(request.POST.get('lc'))
        if start != 0:
            churn_rate = (lost / start) * 100
        else:
            churn_rate = 0
        print("Start Value:", start)
        print("Lost Value:", lost)
        print("Churn Rate:", churn_rate)
        return render(request, 'new.html', {'sv': start, 'lv': lost, 'cr': churn_rate})
    return render(request, 'new.html')
```

urls.py

```
from django.contrib import admin
from django.urls import path
from app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.churn,),
]
```

## OUTPUT

Churn Rate calculator:

![Churn Rate Calculator](<EXPERIMENT-3/Screenshot 2026-11-03 092326.png>)

Sample Input:

![Input](<EXPERIMENT-3/Screenshot 2026-12-02 104054.png>)

Sample Output:

![Output](<EXPERIMENT-3/Screenshot 2026-11-03 092410.png>)

## RESULT

A Django-based CRUD web application was successfully developed to perform Create, Read, Update, and Delete operations on student records using SQLite as the backend database.
