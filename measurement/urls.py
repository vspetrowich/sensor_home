from django.urls import path

from measurement.views import CreateGetSensorView, SensorView, UpdateMeasurement

urlpatterns = [
    #TODO: зарегистрируйте необходимые маршруты
    ##path('sensor/', SensorView.as_view()),
    path('sensors/', CreateGetSensorView.as_view()),
    path('sensors/<int:pk>/', SensorView.as_view()),
    path('measurements/', UpdateMeasurement.as_view()),
]
