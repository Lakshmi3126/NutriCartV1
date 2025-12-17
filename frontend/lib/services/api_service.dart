import 'dart:convert';
import 'dart:io';
import 'package:http/http.dart' as http;

/// Central API service for NutriCart
/// Follows api_contract_v1.json strictly
class ApiService {
  static const String baseUrl = 'http://10.0.2.2:8000';


  /// Generic GET request
  static Future<Map<String, dynamic>> get(String path) async {
    try {
      final response = await http
          .get(Uri.parse('$baseUrl$path'))
          .timeout(const Duration(seconds: 10));

      return _handleResponse(response);
    } on SocketException {
      throw 'No internet connection';
    } on HttpException {
      throw 'Server error';
    } on FormatException {
      throw 'Invalid response format';
    }
  }

  /// Generic POST request
  static Future<Map<String, dynamic>> post(
    String path,
    Map<String, dynamic> body,
  ) async {
    try {
      final response = await http
          .post(
            Uri.parse('$baseUrl$path'),
            headers: {'Content-Type': 'application/json'},
            body: jsonEncode(body),
          )
          .timeout(const Duration(seconds: 10));

      return _handleResponse(response);
    } on SocketException {
      throw 'No internet connection';
    } on HttpException {
      throw 'Server error';
    } on FormatException {
      throw 'Invalid response format';
    }
  }

  /// Generic PUT request
  static Future<Map<String, dynamic>> put(
    String path,
    Map<String, dynamic> body,
  ) async {
    try {
      final response = await http
          .put(
            Uri.parse('$baseUrl$path'),
            headers: {'Content-Type': 'application/json'},
            body: jsonEncode(body),
          )
          .timeout(const Duration(seconds: 10));

      return _handleResponse(response);
    } on SocketException {
      throw 'No internet connection';
    } on HttpException {
      throw 'Server error';
    } on FormatException {
      throw 'Invalid response format';
    }
  }

  /// Response handler (contract-safe)
  static Map<String, dynamic> _handleResponse(http.Response response) {
    if (response.statusCode >= 200 && response.statusCode < 300) {
      return jsonDecode(response.body);
    } else {
      throw 'Request failed (${response.statusCode})';
    }
  }
}
