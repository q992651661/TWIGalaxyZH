// TWIGalaxyZH — TWIGalaxy 设置面板简体中文汉化
// 原理：注入 X（com.atebits.Tweetie2）进程，交换 UIKit 的文本设置方法，
//       命中词表（TWZHTable.m / resources/zh-Hans.json）即替换为中文。

#import <UIKit/UIKit.h>
#import <Foundation/Foundation.h>
#import <objc/runtime.h>

NSDictionary<NSString *, NSString *> *TWZHTable(void);

static NSDictionary *gTable;

static NSString *TWZH(NSString *text) {
    if (![text isKindOfClass:[NSString class]] || text.length == 0) return text;

    for (NSUInteger i = 0; i < text.length; i++) {
        unichar c = [text characterAtIndex:i];
        if (c >= 0x4E00 && c <= 0x9FFF) return text;   // 已经是中文
    }

    if (!gTable) gTable = TWZHTable();

    NSString *hit = gTable[text];
    if (hit) return hit;

    NSString *trimmed = [text stringByTrimmingCharactersInSet:
                         [NSCharacterSet whitespaceAndNewlineCharacterSet]];
    if (trimmed.length && trimmed.length != text.length) {
        hit = gTable[trimmed];
        if (hit) return hit;
    }

    static NSArray<NSArray<NSString *> *> *rules;
    static dispatch_once_t once;
    dispatch_once(&once, ^{
        rules = @[
            @[@"Language set to ", @"语言已切换为 "],
            @[@"Changed to ", @"已切换为 "],
            @[@"Restart the app to apply", @"重启应用后生效"],
            @[@"Downloading video...", @"正在下载视频…"],
            @[@"Downloading video", @"正在下载视频"],
            @[@"Video save failed: ", @"视频保存失败："],
            @[@"Error checking ", @"检测出错："],
        ];
    });
    for (NSArray<NSString *> *r in rules) {
        if ([text hasPrefix:r[0]]) {
            return [r[1] stringByAppendingString:
                    [text substringFromIndex:r[0].length]];
        }
    }
    return text;
}

// 安全交换：原方法若来自父类，先在本类里复制一份再换，
// 绝不会改到父类（否则 UIViewController 的 setTitle: 会被全局污染）。
static void TWZHExchange(Class cls, SEL original, SEL replacement, BOOL isClassMethod) {
    Class target = isClassMethod ? object_getClass((id)cls) : cls;

    Method om = isClassMethod ? class_getClassMethod(cls, original)
                              : class_getInstanceMethod(cls, original);
    Method rm = isClassMethod ? class_getClassMethod(cls, replacement)
                              : class_getInstanceMethod(cls, replacement);
    if (!om || !rm) return;

    if (class_addMethod(target, original,
                        method_getImplementation(om),
                        method_getTypeEncoding(om))) {
        // 原方法继承自父类：本类刚拿到自己的副本，重新取自己那份再换
        om = isClassMethod ? class_getClassMethod(cls, original)
                           : class_getInstanceMethod(cls, original);
        if (!om) return;
    }
    if (method_getImplementation(om) == method_getImplementation(rm)) return;
    method_exchangeImplementations(om, rm);
}

#pragma mark - UILabel

@interface UILabel (TWZH)
- (void)twzh_setText:(NSString *)text;
- (void)twzh_setAttributedText:(NSAttributedString *)attributed;
@end

@implementation UILabel (TWZH)
- (void)twzh_setText:(NSString *)text {
    [self twzh_setText:TWZH(text)];          // 交换后指向原 setText:
}
- (void)twzh_setAttributedText:(NSAttributedString *)attributed {
    if (attributed.length == 0) { [self twzh_setAttributedText:attributed]; return; }
    NSString *cn = TWZH(attributed.string);
    if ([cn isEqualToString:attributed.string]) { [self twzh_setAttributedText:attributed]; return; }
    NSMutableAttributedString *out = [attributed mutableCopy];
    [out.mutableString setString:cn];
    [self twzh_setAttributedText:out];
}
+ (void)load {
    TWZHExchange(self, @selector(setText:), @selector(twzh_setText:), NO);
    TWZHExchange(self, @selector(setAttributedText:), @selector(twzh_setAttributedText:), NO);
}
@end

#pragma mark - UIButton

@interface UIButton (TWZH)
- (void)twzh_setTitle:(NSString *)title forState:(UIControlState)state;
- (void)twzh_setAttributedTitle:(NSAttributedString *)title forState:(UIControlState)state;
@end

@implementation UIButton (TWZH)
- (void)twzh_setTitle:(NSString *)title forState:(UIControlState)state {
    [self twzh_setTitle:TWZH(title) forState:state];
}
- (void)twzh_setAttributedTitle:(NSAttributedString *)title forState:(UIControlState)state {
    if (title.length == 0) { [self twzh_setAttributedTitle:title forState:state]; return; }
    NSString *cn = TWZH(title.string);
    if ([cn isEqualToString:title.string]) {
        [self twzh_setAttributedTitle:title forState:state];
        return;
    }
    NSMutableAttributedString *out = [title mutableCopy];
    [out.mutableString setString:cn];
    [self twzh_setAttributedTitle:out forState:state];
}
+ (void)load {
    TWZHExchange(self, @selector(setTitle:forState:), @selector(twzh_setTitle:forState:), NO);
    TWZHExchange(self, @selector(setAttributedTitle:forState:),
                 @selector(twzh_setAttributedTitle:forState:), NO);
}
@end

#pragma mark - 导航栏 / 输入框

@interface UINavigationItem (TWZH)
- (void)twzh_setTitle:(NSString *)title;
@end
@implementation UINavigationItem (TWZH)
- (void)twzh_setTitle:(NSString *)title { [self twzh_setTitle:TWZH(title)]; }
+ (void)load { TWZHExchange(self, @selector(setTitle:), @selector(twzh_setTitle:), NO); }
@end

@interface UIBarButtonItem (TWZH)
- (void)twzh_setTitle:(NSString *)title;
@end
@implementation UIBarButtonItem (TWZH)
- (void)twzh_setTitle:(NSString *)title { [self twzh_setTitle:TWZH(title)]; }
+ (void)load { TWZHExchange(self, @selector(setTitle:), @selector(twzh_setTitle:), NO); }
@end

@interface UITextField (TWZH)
- (void)twzh_setPlaceholder:(NSString *)placeholder;
@end
@implementation UITextField (TWZH)
- (void)twzh_setPlaceholder:(NSString *)placeholder {
    [self twzh_setPlaceholder:TWZH(placeholder)];
}
+ (void)load {
    TWZHExchange(self, @selector(setPlaceholder:), @selector(twzh_setPlaceholder:), NO);
}
@end

#pragma mark - 弹窗

@interface UIAlertController (TWZH)
- (void)twzh_setTitle:(NSString *)title;
- (void)twzh_setMessage:(NSString *)message;
+ (instancetype)twzh_alertWithTitle:(NSString *)title
                            message:(NSString *)message
                     preferredStyle:(UIAlertControllerStyle)style;
@end
@implementation UIAlertController (TWZH)
- (void)twzh_setTitle:(NSString *)title { [self twzh_setTitle:TWZH(title)]; }
- (void)twzh_setMessage:(NSString *)message { [self twzh_setMessage:TWZH(message)]; }
+ (instancetype)twzh_alertWithTitle:(NSString *)title
                            message:(NSString *)message
                     preferredStyle:(UIAlertControllerStyle)style {
    return [self twzh_alertWithTitle:TWZH(title)
                             message:TWZH(message)
                      preferredStyle:style];
}
+ (void)load {
    TWZHExchange(self, @selector(setTitle:), @selector(twzh_setTitle:), NO);
    TWZHExchange(self, @selector(setMessage:), @selector(twzh_setMessage:), NO);
    TWZHExchange(self, @selector(alertControllerWithTitle:message:preferredStyle:),
                 @selector(twzh_alertWithTitle:message:preferredStyle:), YES);
}
@end

@interface UIAlertAction (TWZH)
+ (instancetype)twzh_actionWithTitle:(NSString *)title
                               style:(UIAlertActionStyle)style
                             handler:(void (^)(UIAlertAction *))handler;
@end
@implementation UIAlertAction (TWZH)
+ (instancetype)twzh_actionWithTitle:(NSString *)title
                               style:(UIAlertActionStyle)style
                             handler:(void (^)(UIAlertAction *))handler {
    return [self twzh_actionWithTitle:TWZH(title) style:style handler:handler];
}
+ (void)load {
    TWZHExchange(self, @selector(actionWithTitle:style:handler:),
                 @selector(twzh_actionWithTitle:style:handler:), YES);
}
@end
