import 'package:flutter/material.dart';

void main() {
  runApp(OrtaklarPCBApp());
}

class OrtaklarPCBApp extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'OrtaklarPCB',
      theme: ThemeData(
        primarySwatch: Colors.blueGrey,
        visualDensity: VisualDensity.adaptivePlatformDensity,
      ),
      home: HomePage(),
    );
  }
}

class HomePage extends StatefulWidget {
  @override
  _HomePageState createState() => _HomePageState();
}

class _HomePageState extends State<HomePage> {
  int _selectedIndex = 0;

  static List<Widget> _pages = <Widget>[
    HomeContent(),
    OrderTrackingContent(),
    ContactContent(),
  ];

  void _onItemTapped(int index) {
    setState(() {
      _selectedIndex = index;
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text('OrtaklarPCB'),
        centerTitle: true,
      ),
      body: Center(
        child: _pages.elementAt(_selectedIndex),
      ),
      bottomNavigationBar: BottomNavigationBar(
        items: const <BottomNavigationBarItem>[
          BottomNavigationBarItem(icon: Icon(Icons.home), label: 'Ana Sayfa'),
          BottomNavigationBarItem(icon: Icon(Icons.track_changes), label: 'Sipariş Takip'),
          BottomNavigationBarItem(icon: Icon(Icons.contact_phone), label: 'İletişim'),
        ],
        currentIndex: _selectedIndex,
        onTap: _onItemTapped,
      ),
    );
  }
}

// Ana Sayfa İçeriği
class HomeContent extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return Column(
      mainAxisAlignment: MainAxisAlignment.center,
      children: [
        Icon(Icons.memory, size: 100, color: Colors.blueGrey),
        SizedBox(height: 20),
        Text(
          'OrtaklarPCB\'ye Hoş Geldiniz',
          style: TextStyle(fontSize: 22, fontWeight: FontWeight.bold),
        ),
        Padding(
          padding: const EdgeInsets.all(16.0),
          child: Text(
            'Yüksek kaliteli PCB üretim ve montaj çözümleri.',
            textAlign: TextAlign.center,
          ),
        ),
      ],
    );
  }
}

// Sipariş Takip İçeriği
class OrderTrackingContent extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.all(20.0),
      child: Column(
        children: [
          TextField(
            decoration: InputDecoration(
              labelText: 'Sipariş Numaranız',
              border: OutlineInputBorder(),
            ),
          ),
          SizedBox(height: 10),
          ElevatedButton(
            onPressed: () {}, 
            child: Text('Sorgula')
          ),
        ],
      ),
    );
  }
}

// İletişim İçeriği
class ContactContent extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return Column(
      mainAxisAlignment: MainAxisAlignment.center,
      children: [
        ListTile(
          leading: Icon(Icons.email),
          title: Text('E-posta'),
          subtitle: Text('info@ortaklarpcb.com'),
        ),
        ListTile(
          leading: Icon(Icons.location_on),
          title: Text('Adres'),
          subtitle: Text('Türkiye'),
        ),
      ],
    );
  }
}