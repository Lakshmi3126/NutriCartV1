import 'package:flutter/material.dart';

class SystemStatusBanner extends StatelessWidget {
  final bool fallbackActive;

  const SystemStatusBanner({
    super.key,
    required this.fallbackActive,
  });

  @override
  Widget build(BuildContext context) {
    if (!fallbackActive) return const SizedBox.shrink();

    return Container(
      width: double.infinity,
      padding: const EdgeInsets.all(12),
      color: Colors.orange.shade100,
      child: Row(
        children: const [
          Icon(Icons.info_outline, color: Colors.orange),
          SizedBox(width: 8),
          Expanded(
            child: Text(
              'Showing cached recommendations due to system issues.',
              style: TextStyle(fontSize: 14),
            ),
          ),
        ],
      ),
    );
  }
}
