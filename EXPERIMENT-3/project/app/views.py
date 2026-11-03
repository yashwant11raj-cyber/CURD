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