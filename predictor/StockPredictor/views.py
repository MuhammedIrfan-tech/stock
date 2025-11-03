from django.shortcuts import render
import os
import joblib
from django.conf import settings
# Create your views here.


Model_file = os.path.join(settings.MODEL_PATH,'stock_price_predictor.pkl')
model = joblib.load(Model_file)
def Home(request):

    return render(request,'Home.html')


def Predictor(request):

    if request.method=='POST':
        open=float(request.POST.get('open'))
        close=float(request.POST.get('close'))
        high=float(request.POST.get('high'))
        low=float(request.POST.get('low'))
        volume=float(request.POST.get('volume'))
        rsi=float(request.POST.get('rsi'))
        macd=float(request.POST.get('macd'))
        bollinger_upper=float(request.POST.get('bollinger_upper'))
        bollinger_lower=float(request.POST.get('bollinger_lower'))
        sentiment_score=float(request.POST.get('sentiment_score'))

        pred = model.predict([[open, close, high, low, volume, rsi, macd, 
            bollinger_upper, bollinger_lower, sentiment_score]])[0]
        
        res = 'Buy' if pred==1 else 'Sell'

        return render(request,'predict.html',{'result':res})


    return render(request,'predict.html')
