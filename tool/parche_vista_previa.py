# -*- coding: utf-8 -*-
"""Agrega la pantalla de vista previa (para cuando no hay Firebase, como en el Preview de FlutterFlow).
Uso: python tool/parche_vista_previa.py archivo.dart [archivo2.dart ...]"""
import sys

REEMPLAZOS = [
    ("import 'package:firebase_auth/firebase_auth.dart';\n",
     "import 'package:firebase_auth/firebase_auth.dart';\nimport 'package:firebase_core/firebase_core.dart';\n"),
    ("class _RepositorioUcaAppState extends State<RepositorioUcaApp> {\n  late final RepoStore store = RepoStore();\n",
     "class _RepositorioUcaAppState extends State<RepositorioUcaApp> {\n"
     "  // En la vista previa de FlutterFlow no hay Firebase: ahí se muestra una pantalla de muestra.\n"
     "  final bool _hayFirebase = _firebaseListo();\n"
     "  late final RepoStore store = RepoStore();\n\n"
     "  static bool _firebaseListo() {\n"
     "    try {\n"
     "      return Firebase.apps.isNotEmpty;\n"
     "    } catch (_) {\n"
     "      return false;\n"
     "    }\n"
     "  }\n"),
    ("  void dispose() {\n    store.dispose();\n",
     "  void dispose() {\n    if (_hayFirebase) store.dispose();\n"),
    ("  Widget build(BuildContext context) {\n    return SizedBox(\n      width: widget.width,\n      height: widget.height,\n      child: RepoScope(",
     "  Widget build(BuildContext context) {\n"
     "    if (!_hayFirebase) {\n"
     "      return SizedBox(\n"
     "        width: widget.width,\n"
     "        height: widget.height,\n"
     "        child: MaterialApp(\n"
     "          debugShowCheckedModeBanner: false,\n"
     "          theme: _theme(Brightness.light),\n"
     "          home: const PreviewScreen(),\n"
     "        ),\n"
     "      );\n"
     "    }\n"
     "    return SizedBox(\n      width: widget.width,\n      height: widget.height,\n      child: RepoScope("),
    ("class OnboardingScreen extends StatefulWidget {",
     "// Pantalla de muestra para la vista previa de FlutterFlow (no necesita Firebase).\n"
     "class PreviewScreen extends StatelessWidget {\n"
     "  const PreviewScreen({super.key});\n\n"
     "  @override\n"
     "  Widget build(BuildContext context) => Scaffold(\n"
     "        body: Container(\n"
     "          decoration: const BoxDecoration(\n"
     "            gradient: LinearGradient(colors: [RC.brand, Color(0xFF0B1020)], begin: Alignment.topCenter, end: Alignment.bottomCenter),\n"
     "          ),\n"
     "          child: Center(\n"
     "            child: Padding(\n"
     "              padding: const EdgeInsets.all(24),\n"
     "              child: Column(mainAxisSize: MainAxisSize.min, children: [\n"
     "                const LogoBox(size: 76),\n"
     "                const SizedBox(height: 18),\n"
     "                Text('Repositorio UCA', style: h(26, color: Colors.white, w: FontWeight.w700)),\n"
     "                const SizedBox(height: 6),\n"
     "                const Text('Material colaborativo entre estudiantes', textAlign: TextAlign.center, style: TextStyle(color: Color(0xFFB8C7F5))),\n"
     "                const SizedBox(height: 26),\n"
     "                Container(\n"
     "                  padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 10),\n"
     "                  decoration: BoxDecoration(color: RC.amber, borderRadius: BorderRadius.circular(30)),\n"
     "                  child: const Text('Vista previa · tocá ▶ para usar la app',\n"
     "                      textAlign: TextAlign.center, style: TextStyle(color: RC.brand, fontWeight: FontWeight.w700)),\n"
     "                ),\n"
     "              ]),\n"
     "            ),\n"
     "          ),\n"
     "        ),\n"
     "      );\n"
     "}\n\n"
     "class OnboardingScreen extends StatefulWidget {"),
]


def parchear(texto):
    if "class PreviewScreen" in texto:
        return texto
    for viejo, nuevo in REEMPLAZOS:
        if texto.count(viejo) != 1:
            raise SystemExit(f"No encontré (o está repetido) este fragmento:\n{viejo[:80]}")
        texto = texto.replace(viejo, nuevo)
    return texto


if __name__ == "__main__":
    for f in sys.argv[1:]:
        t = open(f, encoding="utf-8").read()
        open(f, "w", encoding="utf-8", newline="\n").write(parchear(t))
        print("ok", f)
