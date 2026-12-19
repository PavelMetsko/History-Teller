#import <UIKit/UIKit.h>
#import <WebKit/WebKit.h>
@interface Rome : UIResponder<UIApplicationDelegate>
@property(strong,nonatomic) UIWindow *window;
@end
@implementation Rome
- (BOOL)application:(UIApplication *)application didFinishLaunchingWithOptions:(NSDictionary *)opts {
 self.window=[[UIWindow alloc] initWithFrame:UIScreen.mainScreen.bounds];
 UIViewController *vc=[UIViewController new];
 WKWebViewConfiguration *config=[WKWebViewConfiguration new];
 config.mediaTypesRequiringUserActionForPlayback=WKAudiovisualMediaTypeNone;
 WKWebView *web=[[WKWebView alloc] initWithFrame:self.window.bounds configuration:config];
 web.scrollView.contentInsetAdjustmentBehavior=UIScrollViewContentInsetAdjustmentNever;
 vc.view=web;
 self.window.rootViewController=vc;
 [self.window makeKeyAndVisible];
 NSURL *page=[NSBundle.mainBundle URLForResource:@"Rome10" withExtension:@"html"];
 [web loadFileURL:page allowingReadAccessToURL:page];
 return YES;
}
@end
int main(int argc,char **argv){@autoreleasepool{return UIApplicationMain(argc,argv,nil,NSStringFromClass(Rome.class));}}
