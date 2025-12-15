import 'package:flutter/material.dart';
import 'basicscreen.dart';

class ProfileIntroScreen extends StatelessWidget {
  const ProfileIntroScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Welcome')),
      body: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            const Text(
              'Let’s set up your profile',
              style: TextStyle(fontSize: 20, fontWeight: FontWeight.bold),
            ),
            const SizedBox(height: 24),
            const Text(
  'This information helps NutriCart safely personalize meals and grocery suggestions.',
  textAlign: TextAlign.center,
),
const SizedBox(height: 8),
const Text(
  'You can update these details anytime later.',
  textAlign: TextAlign.center,
),
const SizedBox(height: 24),

            ElevatedButton(
              onPressed: () {
                Navigator.pushReplacement(
                  context,
                  MaterialPageRoute(
                    builder: (_) => const BasicProfileScreen(),
                  ),
                );
              },
              child: const Text('Start'),
            ),
          ],
        ),
      ),
    );
  }
}
