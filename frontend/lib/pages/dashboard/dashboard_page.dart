import 'package:flutter/material.dart';
import '../../widgets/sidebar.dart';
import '../../widgets/stat_card.dart';
import '../../widgets/patrimonio_chart.dart';
import '../../widgets/allocation_chart.dart';

class DashboardPage extends StatelessWidget {
  const DashboardPage({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: Row(
        children: [
          const Sidebar(),

          Container(
            width: 1,
            color: const Color(0xFFE5E7EB),
          ),

          Expanded(
            child: SingleChildScrollView(
              padding: const EdgeInsets.all(32),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  // HEADER
                  Row(
                    mainAxisAlignment: MainAxisAlignment.spaceBetween,
                    children: [
                      const Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Text(
                            'Dashboard',
                            style: TextStyle(
                              fontSize: 28,
                              fontWeight: FontWeight.w700,
                            ),
                          ),
                          SizedBox(height: 5),
                          Text(
                            'Visão geral da sua carteira',
                            style: TextStyle(
                              color: Color(0xFF6B7280),
                              fontSize: 14,
                            ),
                          ),
                        ],
                      ),

                      Row(
                        children: [
                          IconButton(
                            onPressed: () {},
                            icon: const Icon(
                              Icons.notifications_none_rounded,
                            ),
                          ),

                          const SizedBox(width: 10),

                          const CircleAvatar(
                            radius: 20,
                            child: Icon(Icons.person_outline),
                          ),
                        ],
                      ),
                    ],
                  ),

                  const SizedBox(height: 35),

                // CONTEÚDO FUTURO
                LayoutBuilder(
                builder: (context, constraints) {
                    final isSmall = constraints.maxWidth < 900;

                    final cards = [
                    const StatCard(
                        title: 'Patrimônio total',
                        value: 'R\$ 27.430,80',
                        variation: '+4,8% este mês',
                        icon: Icons.account_balance_wallet_outlined,
                    ),
                    const StatCard(
                        title: 'Rentabilidade',
                        value: '+8,42%',
                        variation: '+2,1% este mês',
                        icon: Icons.trending_up_rounded,
                    ),
                    const StatCard(
                        title: 'Aportes',
                        value: 'R\$ 1.500,00',
                        variation: '+R\$ 500 este mês',
                        icon: Icons.savings_outlined,
                    ),
                    const StatCard(
                        title: 'Proventos',
                        value: 'R\$ 384,20',
                        variation: '+12,4% este mês',
                        icon: Icons.payments_outlined,
                    ),
                    ];

                    if (isSmall) {
                    return Column(
                        children: cards
                            .map(
                            (card) => Padding(
                                padding: const EdgeInsets.only(bottom: 16),
                                child: card,
                            ),
                            )
                            .toList(),
                    );
                    }

                    return Row(
                    children: [
                        Expanded(child: cards[0]),
                        const SizedBox(width: 16),
                        Expanded(child: cards[1]),
                        const SizedBox(width: 16),
                        Expanded(child: cards[2]),
                        const SizedBox(width: 16),
                        Expanded(child: cards[3]),
                    ],
                    );
                },
                ),
                const SizedBox(height: 24),

                LayoutBuilder(
                builder: (context, constraints) {
                    if (constraints.maxWidth < 900) {
                    return const Column(
                        children: [
                        PatrimonioChart(),
                        SizedBox(height: 24),
                        AllocationChart(),
                        ],
                    );
                    }

                    return const Row(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                        Expanded(
                        flex: 7,
                        child: PatrimonioChart(),
                        ),

                        SizedBox(width: 24),

                        Expanded(
                        flex: 3,
                        child: AllocationChart(),
                        ),
                    ],
                    );
                },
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