import java.nio.file.*;
import java.util.*;
import teller.engine.*;
import com.decima.historyteller.StoryFeedbackKt;

// Exhaust all scene and cast sets. Engine rules use tags and no slot constraints.
class CheckFrance {
 static String read(String n)throws Exception{return Files.readString(Path.of(System.getProperty("content","Content"),n+".json"));}
 public static void main(String[] args)throws Exception{
  var full=ContentDb.Companion.fromJson(read("rome/characters"),read("rome/scenes"),read("rome/rules"));
  var ru=read("i18n/ru");var en=read("i18n/en");var vi=read("i18n/vi");
  var rows=Files.readAllLines(Path.of(System.getProperty("content","Content"),"revolution","timeline.tsv"));
  if(rows.size()<2 || rows.stream().skip(1).map(r -> r.split("\t")[1]).distinct().count()!=rows.size()-1)throw new AssertionError(rows.size());
  for(String row:rows.subList(1,rows.size())){
   String id=row.split("\t")[1],prefix=id+"_";
   var db=new ContentDb(full.getCharacters(),full.getScenes(),full.getRulesByPriorityDesc().stream().filter(r->r.getId().startsWith(prefix)).toList());
   var l=ContentDb.Companion.loadLevel(read("revolution/levels/"+id));
   int reject=0,win=0;
   var tested=new HashSet<String>(); var options=new ArrayList<Panel>();
   for(String s:l.getScenes())for(int mask=1;mask<(1<<l.getCharacters().size());mask++){
    var people=new ArrayList<String>();
    for(int j=0;j<l.getCharacters().size();j++)if((mask&(1<<j))!=0)people.add(l.getCharacters().get(j));
    if(people.size()<=db.getScenes().get(s).getSlots())options.add(new Panel(s,people));
   }
   // Test each choice in isolation, including an empty scene and partial casts.
   for(int i=0;i<l.getPanels();i++){
    var solo=new ArrayList<Panel>();
    for(int j=0;j<l.getPanels();j++)solo.add(new Panel(null,new ArrayList<>()));
    var ref=l.getSolution().get(i);
    var attempts=new ArrayList<>(options);
    for(String scene:l.getScenes())attempts.add(new Panel(scene,new ArrayList<>()));
    for(var panel:attempts){
     solo.set(i,panel);
     var issue=StoryFeedbackKt.placementIssue(l.getId(),solo,l.getSolution(),false,i);
     boolean wrong=!panel.getSceneId().equals(ref.getSceneId())||!ref.getCharacters().containsAll(panel.getCharacters());
     if(wrong!=(issue!=null))throw new AssertionError(solo.toString());
     if(issue!=null&&tested.add(issue.getKey())&&(!ru.contains(issue.getKey())||!en.contains(issue.getKey())||!vi.contains(issue.getKey())))throw new AssertionError(issue);
     if(StoryFeedbackKt.placementIssue(l.getId(),solo,l.getSolution(),true,i)!=null)throw new AssertionError("solved");
    }
   }
   for(int mask=0;mask<8;mask++){
    var permutation=new ArrayList<Panel>();
    for(int i=0;i<3;i++){
     var p=l.getSolution().get(i);
     var group=new ArrayList<>(p.getCharacters());
     if((mask&(1<<i))!=0)Collections.reverse(group);
     permutation.add(new Panel(p.getSceneId(),group));
    }
    var result=Engine.INSTANCE.run(permutation,full,l.createInitialWorld());
    if(!l.getGoal().isMet(result.getWorld()))throw new AssertionError(id+" reversed cast failed");
   }
   for(int k=0;k<Math.pow(options.size(),l.getPanels());k++){
    var a=new ArrayList<Panel>();int v=k;
    while(a.size()<l.getPanels()){a.add(options.get(v%options.size()));v/=options.size();}
    var result=Engine.INSTANCE.run(a,db,l.createInitialWorld());
    boolean solved=l.getGoal().isMet(result.getWorld());
    boolean warned=false;
    for(int i=0;i<a.size();i++){
     var issue=StoryFeedbackKt.placementIssue(l.getId(),a,l.getSolution(),solved,i);
     if(issue!=null){
      if(tested.add(issue.getKey())&&(!ru.contains(issue.getKey())||!en.contains(issue.getKey())||!vi.contains(issue.getKey())))throw new AssertionError(issue);
      warned=true;
     }
    }
    boolean partial=false;
    for(int i=0;i<a.size();i++)partial|=a.get(i).getCharacters().size()<l.getSolution().get(i).getCharacters().size();
    if(solved&&warned||!solved&&!partial&&!warned)throw new AssertionError(a.toString());
    if(solved){
      for(int i=0;i<3;i++){var ref=l.getSolution().get(i);var p=a.get(i);if(!p.getSceneId().equals(ref.getSceneId())||!new HashSet<>(p.getCharacters()).equals(new HashSet<>(ref.getCharacters())))throw new AssertionError(a);}
      win++;continue;
    }
    reject++;
   }
   if(win!=1)throw new AssertionError(win);
   System.out.println(l.getId()+" unsolved "+reject+" winning "+win);
  }
 }
}
