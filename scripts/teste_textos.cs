// teste_textos <pasta com CharlieMurder.exe modificado> <cultura> : sem abrir o jogo, gera posts de fãs e lê alguns textos
using System; using System.Reflection; using System.Globalization; using System.Threading; using System.IO; using System.Text;
class P { static int Main(string[] a){
  Console.OutputEncoding=Encoding.UTF8;
  var asm=Assembly.LoadFrom(Path.Combine(a[0],"CharlieMurder.exe"));
  Thread.CurrentThread.CurrentUICulture=new CultureInfo(a[1]); Thread.CurrentThread.CurrentCulture=new CultureInfo(a[1]);
  var ct=asm.GetType("CharlieWin.CharlieText");
  foreach(var k in new[]{"yes","email_pc_8_2","test"}) Console.WriteLine(k+" = "+ct.GetProperty(k,BindingFlags.Static|BindingFlags.NonPublic|BindingFlags.Public).GetValue(null,null));
  var rm=(System.Resources.ResourceManager)ct.GetProperty("ResourceManager",BindingFlags.Static|BindingFlags.NonPublic|BindingFlags.Public).GetValue(null,null);
  Console.WriteLine("hc_106 = ["+rm.GetString("hc_106",null)+"] hc_001 = "+rm.GetString("hc_001",null).Replace("\n","|"));
  var ph=asm.GetType("CharlieWin.player.squiddlus.Phraser"); ph.GetMethod("Init",BindingFlags.Static|BindingFlags.Public|BindingFlags.NonPublic).Invoke(null,null);
  var sc=asm.GetType("CharlieWin.player.squiddlus.SquiddleCatalog"); sc.GetMethod("Init",BindingFlags.Static|BindingFlags.Public|BindingFlags.NonPublic).Invoke(null,null);
  asm.GetType("CharlieWin.Rand").GetField("rand",BindingFlags.Static|BindingFlags.Public|BindingFlags.NonPublic).SetValue(null,new Random(7));
  var gp=sc.GetMethod("GetPhrase",BindingFlags.Static|BindingFlags.Public|BindingFlags.NonPublic);
  Console.WriteLine("GetPhrase: "+gp);
  var topic=(System.Collections.IDictionary)sc.GetField("topic",BindingFlags.Static|BindingFlags.Public|BindingFlags.NonPublic).GetValue(null);
  foreach(var t in topic.Keys){ for(int i=0;i<6;i++){ var ps=gp.GetParameters(); var args=new object[ps.Length]; args[0]=i%5; for(int j=1;j<ps.Length;j++) args[j]=ps[j].ParameterType==typeof(int)?(object)0:null; args[ps.Length-1]=t;
      Console.WriteLine("["+t+"] "+gp.Invoke(null,args)); } }
  return 0; } }
