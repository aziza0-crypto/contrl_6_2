
import time

from django.core.cache import cache
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from rest_framework import serializers

from .tasks import send_welcome_email_task


@api_view(['GET'])
def stats_view(request):
    # Проверяем, есть ли статистика в Redis
    stats = cache.get('site_stats')

    if stats is None:
        # Имитация тяжёлого вычисления
        time.sleep(2)

        stats = {
            'users_count': 1000,
            'active_orders': 42,
        }

        # Сохраняем результат на 60 секунд
        cache.set('site_stats', stats, 60)

        return Response({
            'message': 'Данные получены из базы вычислений',
            'source': 'generated',
            'data': stats,
        })

    return Response({
        'message': 'Данные получены из Redis',
        'source': 'cache',
        'data': stats,
    })


@api_view(['POST'])
def register_view(request):
    email = request.data.get('email')

    # Проверяем правильность email
    email_field = serializers.EmailField()

    try:
        email = email_field.run_validation(email)
    except serializers.ValidationError as error:
        return Response(
            {'error': error.detail},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Запускаем задачу асинхронно
    send_welcome_email_task.delay(email)

    return Response(
        {
            'message': 'Регистрация успешна. Письмо отправляется.',
            'email': email,
        },
        status=status.HTTP_201_CREATED
    )
 