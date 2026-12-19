import json,plistlib,shutil,subprocess
from pathlib import Path
src=Path(__file__).resolve().parent
out=src.parents[1]/'dist/rome10'
project=out/'Rome10.xcodeproj'
project.mkdir(exist_ok=True)
shutil.copy(src/'main.m',out/'main.m')
objects={}
def obj(isa,**values):
 key='%024X'%(1+len(objects))
 objects[key]=dict(isa=isa,**values)
 return key
def config(settings):
 return obj('XCConfigurationList',buildConfigurations=[obj('XCBuildConfiguration',name='Debug',buildSettings=settings)],defaultConfigurationName='Debug',defaultConfigurationIsVisible='0')
def file(name,typ,tree='<group>'):
 return obj('PBXFileReference',path=name,lastKnownFileType=typ,sourceTree=tree)
def phase(typ,files):
 return obj('PBX'+typ+'BuildPhase',buildActionMask='2147483647',files=[obj('PBXBuildFile',fileRef=x) for x in files],runOnlyForDeploymentPostprocessing='0')
code=file('main.m','sourcecode.c.objc')
html=file('Rome10.html','text.html')
app=file('Rome10.app','wrapper.application','BUILT_PRODUCTS_DIR')
group=obj('PBXGroup',children=[code,html,app],sourceTree='<group>')
opts=dict(PRODUCT_NAME='Rome10',PRODUCT_BUNDLE_IDENTIFIER='com.decima.romeplay',DEVELOPMENT_TEAM='LG956X5CL5',CODE_SIGN_STYLE='Automatic',TARGETED_DEVICE_FAMILY='1',GENERATE_INFOPLIST_FILE='YES',INFOPLIST_KEY_CFBundleDisplayName='Рим • 10',INFOPLIST_KEY_UILaunchScreen_Generation='YES',INFOPLIST_KEY_UISupportedInterfaceOrientations='UIInterfaceOrientationPortrait',CURRENT_PROJECT_VERSION='1',MARKETING_VERSION='1.0',OTHER_LDFLAGS=['-framework','WebKit','-framework','UIKit'])
target=obj('PBXNativeTarget',name='Rome10',productName='Rome10',productReference=app,productType='com.apple.product-type.application',buildConfigurationList=config(opts),buildPhases=[phase('Sources',[code]),phase('Frameworks',[]),phase('Resources',[html])],buildRules=[],dependencies=[])
root=obj('PBXProject',mainGroup=group,compatibilityVersion='Xcode 14.0',developmentRegion='ru',knownRegions=['ru','Base'],projectDirPath='',projectRoot='',targets=[target],buildConfigurationList=config(dict(SDKROOT='iphoneos',IPHONEOS_DEPLOYMENT_TARGET='17.0',CLANG_ENABLE_MODULES='YES',CLANG_ENABLE_OBJC_ARC='YES')))
(project/'project.pbxproj').write_bytes(plistlib.dumps(dict(archiveVersion='1',objectVersion='56',classes={},objects=objects,rootObject=root)))
