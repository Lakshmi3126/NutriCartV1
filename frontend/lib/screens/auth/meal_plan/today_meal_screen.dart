import 'package:flutter/material.dart';
import '../../pantry/pantry_screen.dart';
import '../../groceries/grocery_list_screen.dart';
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
      appBar: AppBar(title: const Text("Today's Meals")),
      body: Column(
        children: [
          const SystemStatusBanner(),

          Expanded(
            child: ListView.builder(
              padding: const EdgeInsets.all(16),
              itemCount: meals.length,
              itemBuilder: (context, index) {
                return _MealCard(meal: meals[index]);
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
              style: const TextStyle(fontSize: 18, fontWeight: FontWeight.bold),
            ),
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
            Text("• ${explanation['what_changed']}"),
            Text("• ${explanation['why_changed']}"),
            Text("• ${explanation['health_impact']}"),

            const SizedBox(height: 16),

            Row(
              mainAxisAlignment: MainAxisAlignment.spaceEvenly,
              children: const [
                _FeedbackButton(label: 'Eaten', color: Colors.green),
                _FeedbackButton(label: 'Partial', color: Colors.orange),
                _FeedbackButton(label: 'Skipped', color: Colors.red),
              ],
            ),

            const SizedBox(height: 12),
            const Text(
              'Meal plan may update based on your feedback.',
              style: TextStyle(fontSize: 12, color: Colors.grey),
              textAlign: TextAlign.center,
            ),

            const SizedBox(height: 16),

            ElevatedButton(
              onPressed: () {
                Navigator.push(
                  context,
                  MaterialPageRoute(builder: (_) => const PantryScreen()),
                );
              },
              child: const Text('View Pantry'),
            ),

            const SizedBox(height: 8),

            ElevatedButton(
              onPressed: () {
                Navigator.push(
                  context,
                  MaterialPageRoute(
                      builder: (_) => const GroceryListScreen()),
                );
              },
              child: const Text('View Weekly Groceries'),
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
