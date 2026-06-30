import 'package:flutter/material.dart';

// Modelo de datos
class Planta {
  final String nombre;
  final double precio;
  final bool disponible;

  Planta({
    required this.nombre,
    required this.precio,
    required this.disponible,
  });
}

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Tienda de Plantas',
      theme: ThemeData(primarySwatch: Colors.green),
      home: const PantallaListaPlantas(),
      debugShowCheckedModeBanner: false,
    );
  }
}

class PantallaListaPlantas extends StatefulWidget {
  const PantallaListaPlantas({super.key});

  @override
  State<PantallaListaPlantas> createState() => _PantallaListaPlantasState();
}

class _PantallaListaPlantasState extends State<PantallaListaPlantas> {
  final List<Planta> _listaPlantas = [
    Planta(nombre: "Cactus", precio: 15.99, disponible: true),
    Planta(nombre: "Suculenta", precio: 12.50, disponible: false),
    Planta(nombre: "Monstera", precio: 29.90, disponible: true),
  ];

  final TextEditingController _ctrlNombre = TextEditingController();
  final TextEditingController _ctrlPrecio = TextEditingController();

  void _mostrarDialogoAgregar() {
    _ctrlNombre.clear();
    _ctrlPrecio.clear();

    showDialog(
      context: context,
      builder: (context) => AlertDialog(
        title: const Text("Agregar nueva planta"),
        content: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            TextField(
              controller: _ctrlNombre,
              decoration: const InputDecoration(labelText: "Nombre"),
            ),
            const SizedBox(height: 10),
            TextField(
              controller: _ctrlPrecio,
              keyboardType: TextInputType.number,
              decoration: const InputDecoration(labelText: "Precio"),
            ),
          ],
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(context),
            child: const Text("Cancelar"),
          ),
          ElevatedButton(
            onPressed: () {
              if (_ctrlNombre.text.isNotEmpty && _ctrlPrecio.text.isNotEmpty) {
                setState(() {
                  _listaPlantas.add(
                    Planta(
                      nombre: _ctrlNombre.text,
                      precio: double.parse(_ctrlPrecio.text),
                      disponible: true,
                    ),
                  );
                });
                Navigator.pop(context);
              }
            },
            child: const Text("Guardar"),
          ),
        ],
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text("🌿 Tienda de Plantas")),
      floatingActionButton: FloatingActionButton(
        onPressed: _mostrarDialogoAgregar,
        child: const Icon(Icons.add),
      ),
      body: ListView.builder(
        padding: const EdgeInsets.all(8),
        itemCount: _listaPlantas.length,
        itemBuilder: (context, index) {
          final planta = _listaPlantas[index];
          return Card(
            margin: const EdgeInsets.symmetric(vertical: 6),
            elevation: 3,
            child: Padding(
              padding: const EdgeInsets.all(12),
              child: Row(
                children: [
                  const Icon(Icons.eco, size: 60, color: Colors.green),
                  const SizedBox(width: 15),
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(
                          planta.nombre,
                          style: const TextStyle(fontSize: 18, fontWeight: FontWeight.bold),
                        ),
                        const SizedBox(height: 5),
                        Text(
                          "\$${planta.precio.toStringAsFixed(2)}",
                          style: const TextStyle(fontSize: 16),
                        ),
                        const SizedBox(height: 8),
                        Chip(
                          label: Text(
                            planta.disponible ? "Disponible" : "Agotado",
                            style: const TextStyle(color: Colors.white),
                          ),
                          backgroundColor: planta.disponible ? Colors.green : Colors.red,
                        ),
                      ],
                    ),
                  ),
                ],
              ),
            ),
          );
        },
      ),
    );
  }
}
