import 'package:flutter/material.dart';
import 'core/api_client.dart';

void main() => runApp(const NextToppersApp());

class NextToppersApp extends StatelessWidget {
  const NextToppersApp({super.key});
  static const apiBaseUrl = String.fromEnvironment('API_BASE_URL', defaultValue: 'http://10.0.2.2:8000');

  @override
  Widget build(BuildContext context) => MaterialApp(
    title: 'Next Toppers',
    theme: ThemeData(colorSchemeSeed: Colors.indigo, useMaterial3: true),
    home: CourseHome(api: ApiClient(baseUrl: apiBaseUrl)),
  );
}

class CourseHome extends StatefulWidget {
  const CourseHome({super.key, required this.api});
  final ApiClient api;
  @override
  State<CourseHome> createState() => _CourseHomeState();
}

class _CourseHomeState extends State<CourseHome> {
  late Future<Map<String, dynamic>> courses;
  @override
  void initState() { super.initState(); courses = widget.api.get('/api/v1/courses'); }
  @override
  Widget build(BuildContext context) => Scaffold(
    appBar: AppBar(title: const Text('Courses')),
    body: FutureBuilder<Map<String, dynamic>>(
      future: courses,
      builder: (context, snapshot) {
        if (snapshot.connectionState == ConnectionState.waiting) return const Center(child: CircularProgressIndicator());
        if (snapshot.hasError) return Center(child: Text('Could not load courses: ${snapshot.error}'));
        final items = (snapshot.data?['data'] as List<dynamic>? ?? []);
        if (items.isEmpty) return const Center(child: Text('No courses available'));
        return ListView.builder(itemCount: items.length, itemBuilder: (context, index) {
          final item = items[index] as Map<String, dynamic>;
          return ListTile(title: Text(item['name']?.toString() ?? 'Untitled'), subtitle: Text(item['is_demo'] == true ? 'Demo data' : 'Course'));
        });
      },
    ),
  );
}
