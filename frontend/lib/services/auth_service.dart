import '../models/auth_response.dart';
import 'api_service.dart';

class AuthService {
  /// POST /auth/login
  static Future<AuthResponse> login({
    required String email,
    required String password,
  }) async {
    final json = await ApiService.post(
      '/auth/login',
      {
        'email': email,
        'password': password,
      },
    );

    return AuthResponse.fromJson(json);
  }

  /// POST /auth/register
  static Future<AuthResponse> register({
    required String email,
    required String password,
    required String name,
  }) async {
    final json = await ApiService.post(
      '/auth/register',
      {
        'email': email,
        'password': password,
        'name': name,
      },
    );

    return AuthResponse.fromJson(json);
  }
}
