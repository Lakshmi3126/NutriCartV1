import 'package:flutter/material.dart';
import 'screens/auth/login_screen.dart';

void main() {
  runApp(const NutriCartApp());
}

/// Global app-level states.
/// These are NOT business states, only shell safety states.
enum AppStatus {
  loading,
  offline,
  error,
  ready,
}

class NutriCartApp extends StatelessWidget {
  const NutriCartApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'NutriCart',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        useMaterial3: true,
        colorScheme: ColorScheme.fromSeed(
          seedColor: Colors.green,
        ),
      ),
      home: const AppShell(),
    );
  }
}

class AppShell extends StatefulWidget {
  const AppShell({super.key});

  @override
  State<AppShell> createState() => _AppShellState();
}

class _AppShellState extends State<AppShell> {
  /// Default state on app start
  AppStatus _status = AppStatus.loading;

  @override
  void initState() {
    super.initState();

    /// Simulate app preparation.
    /// Later: auth check, cache restore, etc.
    Future.delayed(const Duration(seconds: 2), () {
      if (!mounted) return;
      setState(() {
        _status = AppStatus.ready;
      });
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: _buildContent(),
      ),

      /// TEMP DEV CONTROLS (Phase-1 & Phase-2)
      /// Can be removed after integration
      bottomNavigationBar: _buildDebugControls(),
    );
  }

  Widget _buildContent() {
    switch (_status) {
      case AppStatus.loading:
        return const _LoadingView();

      case AppStatus.offline:
        return const _OfflineView();

      case AppStatus.error:
        return const _ErrorView();

      case AppStatus.ready:
        return const LoginScreen();
    }
  }

  Widget _buildDebugControls() {
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 8),
      height: 56,
      child: Row(
        mainAxisAlignment: MainAxisAlignment.spaceAround,
        children: [
          TextButton(
            onPressed: () => setState(() => _status = AppStatus.loading),
            child: const Text('Loading'),
          ),
          TextButton(
            onPressed: () => setState(() => _status = AppStatus.offline),
            child: const Text('Offline'),
          ),
          TextButton(
            onPressed: () => setState(() => _status = AppStatus.error),
            child: const Text('Error'),
          ),
          TextButton(
            onPressed: () => setState(() => _status = AppStatus.ready),
            child: const Text('Ready'),
          ),
        ],
      ),
    );
  }
}

/// --------------------
/// STATE VIEWS
/// --------------------

class _LoadingView extends StatelessWidget {
  const _LoadingView();

  @override
  Widget build(BuildContext context) {
    return const Center(
      child: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          CircularProgressIndicator(),
          SizedBox(height: 16),
          Text(
            'Preparing NutriCart…',
            style: TextStyle(fontSize: 16),
          ),
        ],
      ),
    );
  }
}

class _OfflineView extends StatelessWidget {
  const _OfflineView();

  @override
  Widget build(BuildContext context) {
    return const Center(
      child: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          Icon(Icons.wifi_off, size: 48),
          SizedBox(height: 16),
          Text(
            'You are offline.',
            style: TextStyle(fontSize: 18, fontWeight: FontWeight.bold),
          ),
          SizedBox(height: 8),
          Text(
            'Showing last known data when available.',
            textAlign: TextAlign.center,
          ),
        ],
      ),
    );
  }
}

class _ErrorView extends StatelessWidget {
  const _ErrorView();

  @override
  Widget build(BuildContext context) {
    return const Center(
      child: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          Icon(Icons.error_outline, size: 48, color: Colors.red),
          SizedBox(height: 16),
          Text(
            'Something went wrong.',
            style: TextStyle(fontSize: 18, fontWeight: FontWeight.bold),
          ),
          SizedBox(height: 8),
          Text(
            'Please try again later.',
            textAlign: TextAlign.center,
          ),
        ],
      ),
    );
  }
}
