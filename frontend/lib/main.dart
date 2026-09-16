import 'package:flutter/material.dart';

import 'pages/dashboard/dashboard_page.dart';
import 'theme/app_theme.dart';

void main() {
  runApp(const InvestorInsightApp());
}

class InvestorInsightApp extends StatelessWidget {
  const InvestorInsightApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Investor Insight',
      debugShowCheckedModeBanner: false,
      theme: AppTheme.lightTheme,
      home: const DashboardPage(),
    );
  }
}