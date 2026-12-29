// medir <exe> <en.txt> <pt.txt> <saida.tsv> : largura (unidades da fonte do jogo) de cada frase EN e PT
using System; using System.IO; using System.Reflection; using System.Text; using System.Linq;
class P { static int Main(string[] a){
  var asm=Assembly.LoadFrom(a[0]); var gl=asm.GetType("CharlieWin.text.Text").GetMethod("GetLength",BindingFlags.Static|BindingFlags.Public|BindingFlags.NonPublic);
  Func<string,float> W=s=>{ float t=0; foreach(var c in s.Replace("\\n","\n")) t+=(float)gl.Invoke(null,new object[]{c}); return t; };
  var en=File.ReadAllLines(a[1],Encoding.UTF8).Where(l=>l.Contains("=")).ToDictionary(l=>l.Substring(0,l.IndexOf('=')),l=>l.Substring(l.IndexOf('=')+1));
  var pt=File.ReadAllLines(a[2],Encoding.UTF8).Where(l=>l.Contains("=")).ToDictionary(l=>l.Substring(0,l.IndexOf('=')),l=>l.Substring(l.IndexOf('=')+1));
  var sb=new StringBuilder(); foreach(var k in en.Keys) sb.Append(k+"\t"+W(en[k])+"\t"+W(pt[k])+"\t"+pt[k]+"\n");
  File.WriteAllText(a[3],sb.ToString(),new UTF8Encoding(false)); Console.WriteLine(gl); return 0; } }
