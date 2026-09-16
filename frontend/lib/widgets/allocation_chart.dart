import 'package:fl_chart/fl_chart.dart';
import 'package:flutter/material.dart';

class AllocationChart extends StatelessWidget {
  const AllocationChart({super.key});

  @override
  Widget build(BuildContext context) {
    const allocations = [
      _AllocationItem(
        name: 'Ações',
        value: 45,
        color: Color(0xFF2563EB),
      ),
      _AllocationItem(
        name: 'FIIs',
        value: 30,
        color: Color(0xFF7C3AED),
      ),
      _AllocationItem(
        name: 'Renda fixa',
        value: 25,
        color: Color(0xFF10B981),
      ),
    ];

    return Container(
      height: 380,
      padding: const EdgeInsets.all(24),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(16),
        border: Border.all(
          color: const Color(0xFFE5E7EB),
        ),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          const Text(
            'Alocação da carteira',
            style: TextStyle(
              fontSize: 18,
              fontWeight: FontWeight.w700,
              color: Color(0xFF111827),
            ),
          ),

          const SizedBox(height: 6),

          const Text(
            'Distribuição por categoria',
            style: TextStyle(
              fontSize: 13,
              color: Color(0xFF6B7280),
            ),
          ),

          const SizedBox(height: 20),

          Expanded(
            child: Center(
              child: SizedBox(
                width: 180,
                height: 180,
                child: Stack(
                  alignment: Alignment.center,
                  children: [
                    PieChart(
                      PieChartData(
                        centerSpaceRadius: 55,
                        sectionsSpace: 3,
                        startDegreeOffset: -90,
                        sections: allocations.map((item) {
                          return PieChartSectionData(
                            value: item.value,
                            color: item.color,
                            radius: 25,
                            showTitle: false,
                          );
                        }).toList(),
                      ),
                    ),

                    const Column(
                      mainAxisSize: MainAxisSize.min,
                      children: [
                        Text(
                          '100%',
                          style: TextStyle(
                            fontSize: 22,
                            fontWeight: FontWeight.w700,
                            color: Color(0xFF111827),
                          ),
                        ),
                        Text(
                          'investido',
                          style: TextStyle(
                            fontSize: 11,
                            color: Color(0xFF6B7280),
                          ),
                        ),
                      ],
                    ),
                  ],
                ),
              ),
            ),
          ),

          const SizedBox(height: 12),

          ...allocations.map(
            (item) => Padding(
              padding: const EdgeInsets.only(bottom: 8),
              child: Row(
                children: [
                  Container(
                    width: 9,
                    height: 9,
                    decoration: BoxDecoration(
                      color: item.color,
                      shape: BoxShape.circle,
                    ),
                  ),

                  const SizedBox(width: 8),

                  Expanded(
                    child: Text(
                      item.name,
                      style: const TextStyle(
                        fontSize: 13,
                        color: Color(0xFF4B5563),
                      ),
                    ),
                  ),

                  Text(
                    '${item.value.toInt()}%',
                    style: const TextStyle(
                      fontSize: 13,
                      fontWeight: FontWeight.w600,
                      color: Color(0xFF111827),
                    ),
                  ),
                ],
              ),
            ),
          ),
        ],
      ),
    );
  }
}

class _AllocationItem {
  final String name;
  final double value;
  final Color color;

  const _AllocationItem({
    required this.name,
    required this.value,
    required this.color,
  });
}