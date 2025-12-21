import 'package:flutter/material.dart';
import '../../../widgets/system_status_banner.dart';


class TodayMealScreen extends StatelessWidget {
  const TodayMealScreen({super.key});

  // MOCK DATA — matches GET /meal-plan/today contract exactly
  final Map<String, dynamic> mockMealPlan = const {
    "date": "2025-01-01",
    "is_reengineered": true,
    "meals": [
      {
        "meal_id": "meal_1",
        "type": "breakfast",
        "name": "Vegetable Upma",
        "nutrition": {
          "calories": 320,
          "protein": 8,
          "carbs": 45,
          "fat": 10,
          "key_micros": ["fiber", "iron"]
        },
        "explanation": {
          "what_changed": "Replaced sugar-heavy breakfast",
          "why_changed": "To stabilize glucose levels",
          "health_impact": "Reduced sugar spike"
        }
      }
    ]
  };

  @override
  Widget build(BuildContext context) {
    final meals = mockMealPlan['meals'] as List;

    return Scaffold(
      appBar: AppBar(
        title: const Text("Today's Meals"),
      ),
     body: Column(
  children: [
    const SystemStatusBanner(fallbackActive: true),

    Expanded(
      child: ListView.builder(
        padding: const EdgeInsets.all(16),
        itemCount: meals.length,
        itemBuilder: (context, index) {
          final meal = meals[index];
          return _MealCard(meal: meal);
        },
      ),
    ),
  ],
),

    );
  }
}

class _MealCard extends StatelessWidget {
  final Map<String, dynamic> meal;

  const _MealCard({required this.meal});

  @override
  Widget build(BuildContext context) {
    final nutrition = meal['nutrition'];
    final explanation = meal['explanation'];

    return Card(
      margin: const EdgeInsets.only(bottom: 16),
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(
              meal['name'],
              style: const TextStyle(
                fontSize: 18,
                fontWeight: FontWeight.bold,
              ),
            ),
            const SizedBox(height: 4),
            Text(
              meal['type'].toString().toUpperCase(),
              style: const TextStyle(color: Colors.grey),
            ),

            const Divider(height: 24),

            Text("Calories: ${nutrition['calories']} kcal"),
            Text("Protein: ${nutrition['protein']} g"),
            Text("Carbs: ${nutrition['carbs']} g"),
            Text("Fat: ${nutrition['fat']} g"),

            const SizedBox(height: 12),

            const Text(
              "Why this meal?",
              style: TextStyle(fontWeight: FontWeight.bold),
            ),
            const SizedBox(height: 6),
            Text("• What changed: ${explanation['what_changed']}"),
            Text("• Why changed: ${explanation['why_changed']}"),
            Text("• Health impact: ${explanation['health_impact']}"),

            const SizedBox(height: 16),

            Row(
              mainAxisAlignment: MainAxisAlignment.spaceEvenly,
              children: const [
                _FeedbackButton(label: 'Eaten', color: Colors.green),
                _FeedbackButton(label: 'Partial', color: Colors.orange),
                _FeedbackButton(label: 'Skipped', color: Colors.red),
              ],
            ),
          ],
        ),
      ),
    );
  }
}

class _FeedbackButton extends StatelessWidget {
  final String label;
  final Color color;

  const _FeedbackButton({
    required this.label,
    required this.color,
  });

  @override
  Widget build(BuildContext context) {
    return ElevatedButton(
      style: ElevatedButton.styleFrom(backgroundColor: color),
      onPressed: () {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(content: Text('Marked as "$label"')),
        );
      },
      child: Text(label),
    );
  }
}
