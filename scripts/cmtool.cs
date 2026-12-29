// cmtool hc  <exe orig> <hard.tsv> <exe saida>         : textos fixos -> CharlieText (ingles no recurso neutro)
// cmtool sat <pt orig.dll> <pt.txt> <hard.tsv> <saida> : satelite pt com o texto PT-BR
// cmtool dump <asm> <nome recurso> <saida.txt>          : lista chave=valor (literal)
using System; using System.IO; using System.Text; using System.Linq; using System.Collections.Generic;
using System.Resources; using dnlib.DotNet; using dnlib.DotNet.Emit;
class P {
  static string Nm(string s){ var b=new StringBuilder(); foreach(char c in s) b.Append(c>126?'?':c); return b.ToString(); }
  static string Un(string s){ return s.Replace("\\n","\n").Replace("\\r","\r"); }
  static List<string[]> Tsv(string p){ var r=new List<string[]>(); foreach(var l in File.ReadAllLines(p,Encoding.UTF8)){ if(l.Length==0) continue; r.Add(l.Split('\t')); } return r; }
  static byte[] Res(Dictionary<string,string> d){ var ms=new MemoryStream(); var w=new ResourceWriter(ms); foreach(var kv in d) w.AddResource(kv.Key,kv.Value); w.Generate(); return ms.ToArray(); }
  static Dictionary<string,string> Read(byte[] b){ var d=new Dictionary<string,string>(); using(var rr=new ResourceReader(new MemoryStream(b))){ var e=rr.GetEnumerator(); while(e.MoveNext()) d[(string)e.Key]=(string)e.Value; } return d; }
  static int Main(string[] a){
    if(a[0]=="dump"){ var m=ModuleDefMD.Load(a[1]); var er=(EmbeddedResource)m.Resources.First(r=>r.Name==a[2]); var d=Read(er.CreateReader().ToArray());
      var sb=new StringBuilder(); foreach(var k in d.Keys.OrderBy(x=>x,StringComparer.Ordinal)) sb.Append(k+"="+d[k].Replace("\n","\\n").Replace("\r","\\r")+"\n"); File.WriteAllText(a[3],sb.ToString(),new UTF8Encoding(false)); Console.WriteLine(d.Count); return 0; }
    if(a[0]=="hc"){
      var m=ModuleDefMD.Load(a[1]); var ct=m.Find("CharlieWin.CharlieText",false);
      var getRM=ct.FindMethod("get_ResourceManager"); var getCul=ct.FindMethod("get_Culture");
      IMethod getStr=null; foreach(var ins in ct.FindMethod("get_yes").Body.Instructions) if(ins.OpCode==OpCodes.Callvirt) getStr=(IMethod)ins.Operand;
      var lines=Tsv(a[2]); var neutro=new Dictionary<string,string>(); int feitos=0;
      foreach(var g in lines.GroupBy(x=>x[0])){
        string tn=g.Key.Substring(0,g.Key.IndexOf("::")), mn=g.Key.Substring(g.Key.IndexOf("::")+2);
        var t=m.Find(tn,false); var md=t.Methods.First(x=>x.Name==mn); var body=md.Body; body.SimplifyBranches();
        var alvo=new List<KeyValuePair<Instruction,string[]>>(); var orig=new Dictionary<Instruction,string>();
        foreach(var l in g){ string en=Un(l[3]); int occ=int.Parse(l[1]), n=0; Instruction hit=null;
          foreach(var ins in body.Instructions) if(ins.OpCode==OpCodes.Ldstr && Nm((string)ins.Operand)==en){ if(n==occ){hit=ins;break;} n++; }
          if(hit==null) throw new Exception("nao achei "+g.Key+" "+l[1]+" "+l[3]);
          alvo.Add(new KeyValuePair<Instruction,string[]>(hit,l)); orig[hit]=(string)hit.Operand; }
        foreach(var kv in alvo){ var ins=kv.Key; Console.WriteLine("  "+kv.Value[2]+" = "+orig[ins].Replace("\n","|").Substring(0,Math.Min(60,orig[ins].Length)).Select(c=>c>126?string.Format("<U+{0:X4}>",(int)c):c.ToString()).Aggregate("",(x,y)=>x+y)); var l=kv.Value; int i=body.Instructions.IndexOf(ins);
          ins.OpCode=OpCodes.Call; ins.Operand=getRM;
          body.Instructions.Insert(i+1,Instruction.Create(OpCodes.Ldstr,l[2]));
          body.Instructions.Insert(i+2,Instruction.Create(OpCodes.Call,getCul));
          body.Instructions.Insert(i+3,Instruction.Create(OpCodes.Callvirt,getStr));
          neutro[l[2]]=orig[ins]; feitos++; }
        body.OptimizeBranches(); body.MaxStack=(ushort)Math.Max((int)body.MaxStack,8); }
      var er=(EmbeddedResource)m.Resources.First(r=>r.Name=="CharlieWin.CharlieText.resources"); int idx=m.Resources.IndexOf(er);
      var d=Read(er.CreateReader().ToArray()); foreach(var kv in neutro) d[kv.Key]=kv.Value;
      m.Resources[idx]=new EmbeddedResource(er.Name,Res(d),er.Attributes);
      if(m.IsILOnly) m.Write(a[3]); else m.NativeWrite(a[3]); Console.WriteLine("trocas: "+feitos+"  chaves neutras: "+d.Count); return 0; }
    if(a[0]=="sat"){
      var m=ModuleDefMD.Load(a[1]); var er=(EmbeddedResource)m.Resources.First(r=>r.Name=="CharlieWin.CharlieText.pt.resources"); int idx=m.Resources.IndexOf(er);
      var d=new Dictionary<string,string>();
      foreach(var l in File.ReadAllLines(a[2],Encoding.UTF8)){ if(l.Length==0) continue; int p=l.IndexOf('='); d[l.Substring(0,p)]=l.Substring(p+1); }
      foreach(var l in Tsv(a[3])) d[l[2]]=Un(l[4]);
      m.Resources[idx]=new EmbeddedResource(er.Name,Res(d),er.Attributes);
      m.Write(a[4]); Console.WriteLine("chaves pt: "+d.Count); return 0; }
    return 1; } }
