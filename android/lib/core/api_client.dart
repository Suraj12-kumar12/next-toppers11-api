import 'dart:convert';
import 'package:http/http.dart' as http;

class ApiClient {
  ApiClient({required this.baseUrl, this.idToken});
  final String baseUrl;
  final String? idToken;

  Future<Map<String, dynamic>> get(String path) async {
    final headers = <String, String>{'Accept': 'application/json'};
    if (idToken != null) headers['Authorization'] = 'Bearer $idToken';
    final response = await http.get(Uri.parse('$baseUrl$path'), headers: headers);
    final body = jsonDecode(response.body) as Map<String, dynamic>;
    if (response.statusCode >= 400) {
      throw Exception(body['detail'] ?? 'API request failed');
    }
    return body;
  }
}
