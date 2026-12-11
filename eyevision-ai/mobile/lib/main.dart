import 'package:flutter/material.dart';

void main() => runApp(const EyeVisionApp());

class EyeVisionApp extends StatelessWidget {
  const EyeVisionApp({super.key});
  @override
  Widget build(BuildContext context) => MaterialApp(
    title: 'EyeVision AI',
    theme: ThemeData(colorScheme: ColorScheme.fromSeed(seedColor: const Color(0xff167d78)), useMaterial3: true),
    home: const CaptureHome(),
  );
}

class CaptureHome extends StatelessWidget {
  const CaptureHome({super.key});
  @override
  Widget build(BuildContext context) => Scaffold(
    appBar: AppBar(title: const Text('EyeVision AI')),
    body: Padding(
      padding: const EdgeInsets.all(24),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        const Text('Capture companion', style: TextStyle(fontSize: 28, fontWeight: FontWeight.bold)),
        const SizedBox(height: 12),
        const Text('Connect a supported imaging device, obtain documented consent, and capture an image for clinician-supervised review.'),
        const SizedBox(height: 24),
        const Card(child: ListTile(leading: Icon(Icons.bluetooth), title: Text('Device connection'), subtitle: Text('Vendor SDK integration required; BLE pairing alone may not provide camera frames.'))),
        const Card(child: ListTile(leading: Icon(Icons.privacy_tip), title: Text('Consent first'), subtitle: Text('Do not capture or upload an image without valid informed consent.'))),
        const Spacer(),
        const Text('Research-only build. No diagnosis or treatment advice.', style: TextStyle(color: Colors.deepOrange)),
      ]),
    ),
  );
}
