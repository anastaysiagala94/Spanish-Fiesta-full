import 'package:flutter/material.dart';

void main() => runApp(SpanishFiestaApp());

class SpanishFiestaApp extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Spanish Fiesta',
      home: FiestaHome(),
      localizationsDelegates: [...],
      supportedLocales: [Locale('en'), Locale('es')],
    );
  }
}

class FiestaHome extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text('¡Bienvenido a la Fiesta!')),
      body: Center(child: Text('Let’s learn and play!')),
    );
  }
}