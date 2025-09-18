from django.shortcuts import render

def index(request):
    context = {}

    # Процентные ставки для разных типов вкладов
    deposit_rates = {
        'simple': 10,
        'best': 20,
        'cosmos': 30
    }

    if request.method == 'POST':
        try:
            # Получаем данные из формы
            deposit_type = request.POST.get('deposit_type', 'simple')
            amount = float(request.POST.get('amount', 10000))
            period = int(request.POST.get('period', 12))

            # Получаем процентную ставку
            rate = deposit_rates.get(deposit_type, 10)

            # Расчет итоговой суммы с ежемесячной капитализацией
            monthly_rate = rate / 100 / 12
            final_amount = amount * ((1 + monthly_rate) ** period)
            final_amount = round(final_amount, 2)

            # Сумма накоплений
            earnings = round(final_amount - amount, 2)

            # Добавляем результаты в контекст
            context.update({
                'final_amount': final_amount,
                'earnings': earnings,
                'calculated': True,
                'selected_deposit_type': deposit_type,
                'amount': amount,
                'period': period,
            })

        except (ValueError, TypeError):
            context['error'] = 'Неверные данные. Пожалуйста, проверьте введенные значения.'

    # Добавляем текущую процентную ставку в контекст
    current_deposit_type = context.get('selected_deposit_type', 'simple')
    context['current_rate'] = deposit_rates.get(current_deposit_type, 10)
    context['deposit_types'] = [
        ('simple', 'Простой (10%)'),
        ('best', 'Лучший (20%)'),
        ('cosmos', 'Просто космос (30%)')
    ]
    return render(request, 'index.html', context)
