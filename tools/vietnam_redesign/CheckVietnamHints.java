import java.nio.file.*;
import java.util.*;
import teller.engine.*;
import com.decima.historyteller.StoryFeedbackKt;

// Exercise the same ordered hint helpers used by BoardModel without spending
// currency on a test phone. Include duplicates, empty panels and swapped beats.
class CheckVietnamHints {
 public static void main(String[] args) throws Exception {
  int trials=0, levels=0;
  try (var files=Files.newDirectoryStream(Path.of(System.getProperty("content","Content"),"vietnam_redesign","levels"),"vr_*.json")) {
   for(var file:files){
    var level=ContentDb.Companion.loadLevel(Files.readString(file));
    var ref=level.getSolution();
    var choices=new ArrayList<>(ref);
    choices.add(new Panel(null,new ArrayList<>()));
    for(var p:ref){
     choices.add(new Panel(p.getSceneId(),new ArrayList<>()));
     var reverse=new ArrayList<>(p.getCharacters());
     Collections.reverse(reverse);
     choices.add(new Panel(p.getSceneId(),reverse));
    }
    for(int k=0;k<Math.pow(choices.size(),ref.size());k++){
     int v=k;
     List<Panel> board=new ArrayList<>();
     for(int i=0;i<ref.size();i++){board.add(choices.get(v%choices.size()));v/=choices.size();}
     int last=-1;
     for(;;){
      Integer j=StoryFeedbackKt.storyHintIndex(board,ref);
      if(j==null)break;
      if(j<=last)throw new AssertionError(file+" no progress "+board);
      var next=StoryFeedbackKt.applyStoryHint(board,ref,j);
      for(int i=0;i<ref.size();i++){
       if(i!=j && board.get(i).equals(ref.get(i)) && !next.get(i).equals(ref.get(i)))
        throw new AssertionError(file+" disturbed a correct panel");
      }
      board=next;
      last=j;
     }
     for(int i=0;i<ref.size();i++){
      var p=board.get(i);var r=ref.get(i);
      if(!Objects.equals(p.getSceneId(),r.getSceneId())||!new HashSet<>(p.getCharacters()).equals(new HashSet<>(r.getCharacters())))
       throw new AssertionError(file+" stalled on "+board);
     }
     trials++;
    }
    levels++;
   }
  }
  System.out.println(levels+" levels, "+trials+" hint sequences OK");
 }
}
