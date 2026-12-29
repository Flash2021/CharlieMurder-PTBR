// dump_il <CharlieMurder.exe> <saida.txt> : listagem IL de todos os métodos (entrada do scripts/gerar_hard.py = dump/il_all.txt)
// compilar: csc -r:dnlib.dll dump_il.cs
// grava em cp850 com "melhor equivalente" (como o console do Windows em português): ɋ vira ?, aspas curvas viram retas
using System; using System.IO; using System.Text; using dnlib.DotNet;
class P {
  static void Main(string[] a) {
    var m = ModuleDefMD.Load(a[0]); var sb = new StringBuilder();
    foreach (var t in m.GetTypes()) foreach (var me in t.Methods) {
      if (!me.HasBody) continue;
      sb.Append("== " + t.FullName + "::" + me.Name + "\r\n");
      foreach (var i in me.Body.Instructions) sb.Append(i.ToString() + "\r\n");
    }
    File.WriteAllText(a[1], sb.ToString(), Encoding.GetEncoding(850));
  }
}
