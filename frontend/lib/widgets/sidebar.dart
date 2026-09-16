import 'package:flutter/material.dart';

class Sidebar extends StatelessWidget {
  const Sidebar({super.key});

  @override
  Widget build(BuildContext context) {
    return Container(
      width: 250,
      color: Colors.white,
      padding: const EdgeInsets.symmetric(
        horizontal: 20,
        vertical: 28,
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          const Row(
            children: [
              Icon(
                Icons.show_chart_rounded,
                size: 30,
                color: Color(0xFF2563EB),
              ),
              SizedBox(width: 10),
              Text(
                'Investor Insight',
                style: TextStyle(
                  fontSize: 20,
                  fontWeight: FontWeight.w700,
                ),
              ),
            ],
          ),

          const SizedBox(height: 45),

          const _MenuItem(
            icon: Icons.dashboard_rounded,
            title: 'Dashboard',
            selected: true,
          ),

          const _MenuItem(
            icon: Icons.account_balance_wallet_outlined,
            title: 'Carteira',
          ),

          const _MenuItem(
            icon: Icons.candlestick_chart_outlined,
            title: 'Ativos',
          ),

          const _MenuItem(
            icon: Icons.flag_outlined,
            title: 'Metas',
          ),

          const _MenuItem(
            icon: Icons.calculate_outlined,
            title: 'Simulador',
          ),

          const Spacer(),

          const _MenuItem(
            icon: Icons.settings_outlined,
            title: 'Configurações',
          ),
        ],
      ),
    );
  }
}

class _MenuItem extends StatelessWidget {
  final IconData icon;
  final String title;
  final bool selected;

  const _MenuItem({
    required this.icon,
    required this.title,
    this.selected = false,
  });

  @override
  Widget build(BuildContext context) {
    return Container(
      margin: const EdgeInsets.only(bottom: 8),
      decoration: BoxDecoration(
        color: selected
            ? const Color(0xFFEFF6FF)
            : Colors.transparent,
        borderRadius: BorderRadius.circular(10),
      ),
      child: ListTile(
        dense: true,
        leading: Icon(
          icon,
          color: selected
              ? const Color(0xFF2563EB)
              : const Color(0xFF6B7280),
        ),
        title: Text(
          title,
          style: TextStyle(
            fontWeight:
                selected ? FontWeight.w600 : FontWeight.w500,
            color: selected
                ? const Color(0xFF2563EB)
                : const Color(0xFF374151),
          ),
        ),
      ),
    );
  }
}