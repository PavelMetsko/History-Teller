"""Run both native menu policies against the same saved-progress fixtures."""
from pathlib import Path
import json
import os
import shutil
import subprocess as sp
import tempfile

root=Path(__file__).resolve().parents[1]
android=root/'android/app/src/main/kotlin/com/decima/historyteller/Root.kt'
ios=root/'ios/App/Sources/RootView.swift'
# Bookmark, previous ID, language, completed and disabled lists, expected CTA.
cases=[
    (None,None,'ru',[],[],'r1:1:false'),
    (None,None,'vi',[],[],'v1:1:false'),
    ('rome','r1','vi',[],[],'r1:1:true'),
    ('rome','r1','vi',['r1'],[],'r1001:2:true'),
    ('rome','r2','en',['r1','r2'],[],'r1001:2:true'),
    ('rome','v2','en',['r1','v2'],[],'r1001:2:true'),
    ('','v2','en',['v2'],[],'r1:1:false'),
    (None,'v1','en',['v1'],[],'v2:2:true'),
    ('retired','old','en',['v1'],[],'v2:2:true'),
    ('rome','r1','en',['r1'],['r1001'],'r2:2:true'),
    ('rome','r1','en',[],['r1','r1001','r2'],'v1:1:false'),
    ('rome','r2','en',['r1','r1001','r2'],[],'v1:1:false'),
    (None,None,'en',['r1','r1001','r2','v1','v2'],[],'none'),
]
def native(file):
    return file.read_text().split('// STORY_TARGET\n')[1]
def literals(kotlin):
    for book,last,lang,done,off,expected in cases:
        def value(x):
            if x is None:return 'null' if kotlin else 'nil'
            if isinstance(x,list) and kotlin:return 'setOf<String>('+','.join(map(json.dumps,x))+')'
            return json.dumps(x)
        args=','.join(map(value,[book,last,lang,done,off,expected]))
        yield ('test('+args+')')
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)
    (path/'main.swift').write_text(native(ios)+'''
func test(_ book:String?,_ last:String?,_ lang:String,_ done:[String],_ off:[String],_ expected:String) {
    let pick = storyTarget(chapters:[("rome",["r1","r1001","r2"]),("vietnam",["v1","v2"])],
        bookmark:book,last:last,lang:lang,solved:done.contains,disabled:off.contains)
    let actual = pick.map { $0.id + ":" + String($0.number) + ":" + String($0.resume) } ?? "none"
    precondition(actual==expected,actual+" vs "+expected)
}
'''+'\n'.join(literals(False)))
    sp.run(['swiftc','-module-cache-path',str(path/'modules'),'main.swift','-o','test'],cwd=tmp,check=True)
    sp.run(['./test'],cwd=tmp,check=True)
    print('Swift',len(cases),'OK',flush=True)
    (path/'Test.kt').write_text(native(android)+'''
fun test(book:String?,last:String?,lang:String,done:Set<String>,off:Set<String>,expected:String){
    val pick = storyTarget(listOf("rome" to listOf("r1","r1001","r2"),"vietnam" to listOf("v1","v2")),
        book,last,lang,done::contains,off::contains)
    val actual = pick?.let { it.id + ":" + it.number + ":" + it.resume } ?: "none"
    check(actual==expected) { actual+" vs "+expected }
}
fun main(){
'''+'\n'.join(literals(True))+'\n}')
    studio=Path(os.environ.get('ANDROID_STUDIO','/Applications/Android Studio.app/Contents'))
    java=shutil.which('java') if not studio.exists() else str(studio/'jbr/Contents/Home/bin/java')
    if shutil.which('kotlinc'):
        sp.run(['kotlinc','Test.kt','-include-runtime','-d','test.jar'],cwd=tmp,check=True)
        sp.run([java,'-jar','test.jar'],cwd=tmp,check=True)
    else:
        lib=studio/'plugins/Kotlin/kotlinc/lib'
        sp.run([java,'-cp',str(lib/'*'),'org.jetbrains.kotlin.cli.jvm.K2JVMCompiler','-no-stdlib','-no-reflect',
                '-cp',str(lib/'kotlin-stdlib.jar'),'-d','classes','Test.kt'],cwd=tmp,check=True)
        sp.run([java,'-cp','classes'+os.pathsep+str(lib/'kotlin-stdlib.jar'),'TestKt'],cwd=tmp,check=True)
    print('Kotlin',len(cases),'OK')
