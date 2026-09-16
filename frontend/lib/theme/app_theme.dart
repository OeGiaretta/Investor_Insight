import 'package:flutter/material.dart';

class AppTheme {
  static const Color background = Color(0xFFF7F8FA);
  static const Color surface = Colors.white;
  static const Color primary = Color(0xFF2563EB);
  static const Color textPrimary = Color(0xFF111827);
  static const Color textSecondary = Color(0xFF6B7280);
  static const Color border = Color(0xFFE5E7EB);

  static ThemeData get lightTheme {
    return ThemeData(
      useMaterial3: true,
      scaffoldBackgroundColor: background,
      colorScheme: ColorScheme.fromSeed(
        seedColor: primary,
        brightness: Brightness.light,
      ),
      fontFamily: 'Arial',
    );
  }
}