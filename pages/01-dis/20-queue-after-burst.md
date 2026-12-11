---
routeAlias: queue-after-burst
---

# Всплеск закончился. Что осталось в очереди?

Один парный прогон перегрузки, начальное состояние генератора 0.

<svg viewBox="0 0 760 208" class="w-full h-52" role="img" aria-label="Остаток очереди: на 25-й секунде 687 без общего лимита против 255 с лимитом; на 60-й — 279 против нуля.">
  <path d="M65 15 V164 H715" fill="none" stroke="currentColor" />
  <g fill="currentColor" style="font-size: 14px" text-anchor="end"><text x="55" y="28">700</text><text x="55" y="168">0</text></g>
  <g fill="currentColor" style="font-size: 14px" text-anchor="middle"><text x="65" y="190">20</text><text x="146" y="190">25</text><text x="309" y="190">35</text><text x="715" y="190">60 с</text></g>
  <path d="M146 17 V164" stroke="currentColor" stroke-dasharray="3 5" />
  <polyline points="65,164 146,27 227,33 309,49 390,72 471,83 552,94 634,105 715,108" fill="none" stroke="currentColor" stroke-width="4" />
  <polyline points="65,164 146,113 227,161 309,164 390,164 471,164 552,164 634,164 715,164" fill="none" stroke="var(--accent-600)" stroke-width="4" stroke-dasharray="10 4" />
  <g fill="currentColor" style="font-size: 16px"><text x="156" y="20">А · без общего лимита: 687</text><text x="156" y="107">Б · с общим лимитом: 255</text><text x="715" y="96" text-anchor="end">А · 279</text><text x="715" y="155" text-anchor="end">Б · очередь пуста</text></g>
</svg>

На 25-й секунде внешний поток вернулся к фону. Ещё через 35 секунд очередь без общего лимита всё ещё держит 279 запросов. Линии соединяют отсчёты с шагом 5 секунд.

<!-- Пятисекундная сетка скрывает пик: у А было 730 запросов на 25,6 с. На отметке 26,0 с осталось 719. Это отдельная траектория, не среднее тридцати прогонов. -->
