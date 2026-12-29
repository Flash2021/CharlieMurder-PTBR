// zcmdump <exe> <master.zcm> <saida.tsv> : lista textura, celula, srcRect, origin
using System; using System.IO; using System.Reflection; using System.Text;
class P{ static int Main(string[] a){
 var asm=Assembly.LoadFrom(a[0]);
 var tX=asm.GetType("SheetEdit.TextureSheet.XTexture");
 var cm=asm.GetReferencedAssemblies();
 ConstructorInfo ci=null; foreach(var c in tX.GetConstructors()){ var ps=c.GetParameters(); if(ps.Length==2&&ps[0].ParameterType==typeof(BinaryReader)) ci=c; }
 var br=new BinaryReader(File.OpenRead(a[1])); int n=br.ReadInt32(); var sb=new StringBuilder();
 for(int i=0;i<n;i++){ var t=ci.Invoke(new object[]{br,null});
  string name=(string)tX.GetField("name").GetValue(t); var cells=(Array)tX.GetField("cell").GetValue(t);
  foreach(var c in cells){ var ct=c.GetType(); var r=ct.GetField("srcRect").GetValue(c); var o=ct.GetField("origin").GetValue(c);
   sb.AppendLine(name+"\t"+ct.GetField("name").GetValue(c)+"\t"+r+"\t"+o); } }
 File.WriteAllText(a[2],sb.ToString()); Console.WriteLine(n+" texturas"); return 0; } }
