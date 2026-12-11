"""Эксперимент со слайдов 19–24. Запуск из корня репозитория:
uv run --no-project --python 3.12 --with numpy==2.5.5 public/experiment.py
"""

from collections import deque
from statistics import median
import numpy as np

def run(seed, scenario, policy, sensor_lag=0):
    """Шаг модели 0,1 с. sensor_lag — запаздывание показаний, в шагах."""
    rng = np.random.default_rng(seed)
    rates = np.full(900, 4.5)
    if scenario == 'overload':
        rates[200:250] = 14
    arrivals = rng.poisson(rates)
    births = np.repeat(np.arange(900), arrivals)
    slow = rng.random(len(births)) < .5
    ok = np.zeros(len(births), dtype=bool)
    cohort = (births >= 200) & (births < 600)
    queue = deque()
    retry_at = [[] for _ in range(920)]
    lengths, averages, activations = [], [], []
    limited = policy == 'B'
    order_id = repeats = first_in_deadline = 0

    for t in range(920):
        if t % 10 == 0:
            used = 0
        if policy == 'C':
            end = t - sensor_lag
            if end >= 5 and t % 5 == 0:
                averages.append(sum(lengths[end-5:end]) / 5)
                if (not limited and len(averages) >= 3
                        and averages[-3] < averages[-2] < averages[-1]
                        and averages[-1] >= 10):
                    limited = True
                    activations.append(t / 10)
            if limited and end >= 20 and max(lengths[end-20:end]) <= 5:
                limited = False

        for _ in range(arrivals[t] if t < 900 else 0):
            queue.append((order_id, t, False))
            retry_at[t+6].append(order_id)
            order_id += 1
        for i in retry_at[t]:
            if not ok[i] and (not limited or used < 10):
                queue.append((i, t, True))
                repeats += int(cohort[i])
                used += 1
        for _ in range(min(10, len(queue))):
            i, sent, repeated = queue.popleft()
            lag = 7 if (scenario == 'delay' and not repeated
                        and 200 <= sent < 250 and slow[i]) else 0
            arrival = t + 1 + lag
            if not repeated and cohort[i] and arrival <= births[i] + 11:
                first_in_deadline += 1
            if arrival <= sent + 5 and arrival <= births[i] + 11:
                ok[i] = True
        lengths.append(len(queue))

    start = next((t for t in range(250, 881)
                  if max(lengths[t:t+20]) <= 5), None)
    recovery = (start-250)/10 if start is not None else float('inf')
    return int(ok[cohort].sum()), int(cohort.sum()), repeats, recovery, activations, lengths, first_in_deadline

def report(scenario, policy, lag=0):
    runs = [run(seed, scenario, policy, lag) for seed in range(30)]
    good, n, repeats = [sum(row[i] for row in runs) for i in range(3)]
    recovery = [row[3] for row in runs]
    print(scenario, policy, lag/10, good, n, repeats, round(100*good/n, 2),
          median(recovery), sum(np.isfinite(recovery)))
    if scenario == 'delay' and policy == 'B':
        first = sum(row[6] for row in runs)
        print(f'  Первые ответы в общем дедлайне: {first}; заказы с принятым ответом: {good}')
        assert (first, good, n) == (53932, 52310, 53932)
    if scenario == 'overload' and policy in 'AB':
        queue = runs[0][5]
        print('  Очередь (seed 0, с 20 до 60 с через 5 с):',
              [queue[10*s-1] for s in range(20, 61, 5)])
        if policy == 'A':
            peak = max(queue[250:900])
            at = (queue.index(peak, 250, 900) + 1) / 10
            print(f'  Пик после всплеска: {peak} на {at} с; на 26 с: {queue[259]}')
            assert (peak, at, queue[259]) == (730, 25.6, 719)

if __name__ == '__main__':
    print('Сценарий Политика Лаг(с) В_срок Всего Повторы В_срок(%) До_начала_окна(с,медиана) Восстановлений_из_30')
    for scenario in ['delay', 'overload']:
        for policy in 'ABC':
            report(scenario, policy)
    for lag in [10, 20, 50]:
        report('overload', 'C', lag)
