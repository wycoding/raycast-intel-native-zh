#import <AppKit/AppKit.h>
#import <UniformTypeIdentifiers/UniformTypeIdentifiers.h>

static NSString *const OfficialPath = @"/Applications/Raycast.app";

@interface Launcher : NSObject <NSApplicationDelegate, NSTextFieldDelegate>
@property NSWindow *window;
@property NSTextField *source;
@property NSTextField *status;
@property NSTextField *details;
@property NSButton *chooseButton;
@property NSButton *checkButton;
@property NSButton *buildButton;
@property NSButton *openButton;
@property NSButton *revealButton;
@property NSButton *officialButton;
@property NSProgressIndicator *progress;
@property NSURL *preview;
@property NSURL *verifiedSource;
@property BOOL busy;
@end

@implementation Launcher

- (NSButton *)button:(NSString *)title action:(SEL)action {
    return [NSButton buttonWithTitle:title target:self action:action];
}

- (void)applicationDidFinishLaunching:(NSNotification *)notification {
    NSMenu *menu = [NSMenu new];
    NSMenuItem *appItem = [NSMenuItem new];
    [menu addItem:appItem];
    appItem.submenu = [NSMenu new];
    [appItem.submenu addItemWithTitle:@"退出汉化工具" action:@selector(terminate:) keyEquivalent:@"q"];
    NSApp.mainMenu = menu;

    self.window = [[NSWindow alloc] initWithContentRect:NSMakeRect(0, 0, 610, 330)
        styleMask:NSWindowStyleMaskTitled | NSWindowStyleMaskClosable
        backing:NSBackingStoreBuffered defer:NO];
    self.window.title = @"Raycast Intel 汉化工具";

    NSTextField *heading = [NSTextField labelWithString:@"生成 Raycast 中文试用副本"];
    heading.font = [NSFont systemFontOfSize:22 weight:NSFontWeightSemibold];
    NSTextField *intro = [NSTextField wrappingLabelWithString:
        @"适用于 Intel Mac 上的官方 Raycast 1.104.39。中文副本单独保存，使用离线沙盒。"];

    NSTextField *sourceLabel = [NSTextField labelWithString:@"官方应用位置"];
    self.source = [NSTextField textFieldWithString:OfficialPath];
    self.source.accessibilityLabel = @"官方应用位置";
    self.source.delegate = self;
    self.source.target = self;
    self.source.action = @selector(check:);
    [self.source setContentHuggingPriority:NSLayoutPriorityDefaultLow forOrientation:NSLayoutConstraintOrientationHorizontal];
    self.chooseButton = [self button:@"选择…" action:@selector(choose:)];
    self.checkButton = [self button:@"检查版本" action:@selector(check:)];
    NSStackView *sourceRow = [NSStackView stackViewWithViews:@[self.source, self.chooseButton, self.checkButton]];
    sourceRow.spacing = 8;

    self.status = [NSTextField labelWithString:@""];
    self.status.font = [NSFont systemFontOfSize:15 weight:NSFontWeightSemibold];
    self.details = [NSTextField wrappingLabelWithString:@""];
    self.details.selectable = YES;
    self.details.lineBreakMode = NSLineBreakByCharWrapping;
    self.progress = [[NSProgressIndicator alloc] initWithFrame:NSZeroRect];
    self.progress.style = NSProgressIndicatorStyleSpinning;
    self.progress.controlSize = NSControlSizeSmall;
    self.progress.displayedWhenStopped = NO;
    NSStackView *statusRow = [NSStackView stackViewWithViews:@[self.status, self.progress]];
    statusRow.spacing = 8;

    self.buildButton = [self button:@"生成中文副本" action:@selector(build:)];
    self.openButton = [self button:@"打开中文副本" action:@selector(openPreview:)];
    self.revealButton = [self button:@"在访达中显示" action:@selector(reveal:)];
    self.officialButton = [self button:@"返回官方 Raycast" action:@selector(openOfficial:)];
    NSStackView *actions = [NSStackView stackViewWithViews:@[self.buildButton, self.openButton, self.revealButton, self.officialButton]];
    actions.spacing = 8;

    NSView *content = self.window.contentView;
    NSArray<NSView *> *views = @[heading, intro, sourceLabel, sourceRow, statusRow, self.details, actions];
    for (NSView *view in views) {
        view.translatesAutoresizingMaskIntoConstraints = NO;
        [content addSubview:view];
        [view.leadingAnchor constraintEqualToAnchor:content.leadingAnchor constant:24].active = YES;
    }
    [NSLayoutConstraint activateConstraints:@[
        [heading.topAnchor constraintEqualToAnchor:content.topAnchor constant:24],
        [intro.topAnchor constraintEqualToAnchor:heading.bottomAnchor constant:8],
        [intro.trailingAnchor constraintEqualToAnchor:content.trailingAnchor constant:-24],
        [sourceLabel.topAnchor constraintEqualToAnchor:intro.bottomAnchor constant:25],
        [sourceRow.topAnchor constraintEqualToAnchor:sourceLabel.bottomAnchor constant:5],
        [sourceRow.trailingAnchor constraintEqualToAnchor:content.trailingAnchor constant:-24],
        [statusRow.topAnchor constraintEqualToAnchor:sourceRow.bottomAnchor constant:24],
        [self.details.topAnchor constraintEqualToAnchor:statusRow.bottomAnchor constant:7],
        [self.details.trailingAnchor constraintEqualToAnchor:content.trailingAnchor constant:-24],
        [self.details.bottomAnchor constraintLessThanOrEqualToAnchor:actions.topAnchor constant:-12],
        [actions.bottomAnchor constraintEqualToAnchor:content.bottomAnchor constant:-21],
    ]];

    [self.window center];
    [self.window makeKeyAndOrderFront:nil];
    [self.window makeFirstResponder:nil];
    [NSApp activateIgnoringOtherApps:YES];
    [self check:nil];
}

- (BOOL)applicationShouldTerminateAfterLastWindowClosed:(NSApplication *)application {
    return YES;
}

- (NSApplicationTerminateReply)applicationShouldTerminate:(NSApplication *)application {
    return self.busy ? NSTerminateCancel : NSTerminateNow;
}

- (void)controlTextDidChange:(NSNotification *)notification {
    self.buildButton.enabled = NO;
    self.status.stringValue = @"等待检查";
    self.details.stringValue = @"点击「检查版本」校验刚输入的应用位置。";
}

- (void)choose:(id)sender {
    NSOpenPanel *panel = NSOpenPanel.openPanel;
    panel.allowedContentTypes = @[UTTypeApplicationBundle];
    panel.directoryURL = [NSURL fileURLWithPath:@"/Applications" isDirectory:YES];
    panel.treatsFilePackagesAsDirectories = NO;
    panel.prompt = @"选择 Raycast";
    [panel beginSheetModalForWindow:self.window completionHandler:^(NSModalResponse result) {
        if (result == NSModalResponseOK) {
            self.source.stringValue = panel.URL.path;
            [self check:nil];
        }
    }];
}

- (void)check:(id)sender {
    [self performPatch:NO];
}

- (void)build:(id)sender {
    [self performPatch:YES];
}

- (void)performPatch:(BOOL)generate {
    if (self.busy) return;
    NSString *source = [self.source.stringValue stringByTrimmingCharactersInSet:NSCharacterSet.whitespaceAndNewlineCharacterSet];
    if (source.length == 0) {
        self.buildButton.enabled = NO;
        self.status.stringValue = @"需要 Raycast 应用";
        self.details.stringValue = @"请输入应用位置或点击「选择…」。";
        return;
    }

    self.busy = YES;
    self.source.enabled = self.chooseButton.enabled = self.checkButton.enabled = self.buildButton.enabled = NO;
    self.openButton.enabled = self.revealButton.enabled = self.officialButton.enabled = NO;
    [self.window standardWindowButton:NSWindowCloseButton].enabled = NO;
    [self.progress startAnimation:nil];
    self.status.stringValue = generate ? @"正在生成中文副本…" : @"正在检查官方应用…";
    self.details.stringValue = generate ? @"正在复制、应用中文补丁并签名。请稍候。" : @"正在核对版本、文件指纹和官方签名。";

    NSURL *worker = [NSBundle.mainBundle URLForAuxiliaryExecutable:@"PatchWorker"];
    dispatch_async(dispatch_get_global_queue(QOS_CLASS_USER_INITIATED, 0), ^{
        NSTask *task = [NSTask new];
        task.executableURL = worker;
        task.arguments = generate ? @[@"--source", source] : @[@"--check", @"--source", source];
        task.environment = @{@"PATH": @"", @"HOME": NSHomeDirectory(), @"TMPDIR": NSTemporaryDirectory()};
        NSPipe *outputPipe = [NSPipe pipe];
        NSPipe *errorPipe = [NSPipe pipe];
        task.standardOutput = outputPipe;
        task.standardError = errorPipe;

        NSError *launchError = nil;
        NSString *lastLine = nil;
        NSDictionary *result = nil;
        if (worker && [task launchAndReturnError:&launchError]) {
            // Drain both pipes concurrently so verbose system tools cannot block the worker.
            dispatch_group_t drain = dispatch_group_create();
            __block NSData *diagnostics;
            dispatch_group_async(drain, dispatch_get_global_queue(QOS_CLASS_USER_INITIATED, 0), ^{
                diagnostics = [errorPipe.fileHandleForReading readDataToEndOfFile];
            });
            NSData *data = [outputPipe.fileHandleForReading readDataToEndOfFile];
            [task waitUntilExit];
            dispatch_group_wait(drain, DISPATCH_TIME_FOREVER);
            if (task.terminationStatus == 0 && data.length) {
                id decoded = [NSJSONSerialization JSONObjectWithData:data options:0 error:nil];
                if ([decoded isKindOfClass:NSDictionary.class]) result = decoded;
            } else {
                NSString *output = [[NSString alloc] initWithData:diagnostics encoding:NSUTF8StringEncoding];
                lastLine = [[output stringByTrimmingCharactersInSet:NSCharacterSet.newlineCharacterSet]
                    componentsSeparatedByString:@"\n"].lastObject;
            }
        } else {
            lastLine = launchError.localizedDescription ?: @"找不到内置补丁程序，请重新解压工具。";
        }

        NSString *value = result[generate ? @"app" : @"version"];
        dispatch_async(dispatch_get_main_queue(), ^{
            self.busy = NO;
            [self.progress stopAnimation:nil];
            self.source.enabled = self.chooseButton.enabled = self.checkButton.enabled = self.officialButton.enabled = YES;
            [self.window standardWindowButton:NSWindowCloseButton].enabled = YES;
            if (value.length) self.verifiedSource = [NSURL fileURLWithPath:source.stringByExpandingTildeInPath isDirectory:YES];
            if (value.length && generate) {
                self.preview = [NSURL fileURLWithPath:value isDirectory:YES];
                self.status.stringValue = @"中文副本已生成";
                self.details.stringValue = value;
            } else if (value.length) {
                self.status.stringValue = [NSString stringWithFormat:@"官方 Raycast %@，检查通过", value];
                self.details.stringValue = @"点击「生成中文副本」。默认保存在资源库的 Application Support/Raycast Intel Zh 文件夹。";
            } else {
                self.status.stringValue = generate ? @"生成失败" : @"检查未通过";
                self.details.stringValue = lastLine.length ? lastLine : @"内置补丁程序未返回有效结果。";
            }
            self.buildButton.enabled = value.length > 0 || generate;
            self.openButton.enabled = self.revealButton.enabled = self.preview != nil;
        });
    });
}

- (void)openApp:(NSURL *)url label:(NSString *)label {
    if (!url) return;
    [NSWorkspace.sharedWorkspace openApplicationAtURL:url configuration:[NSWorkspaceOpenConfiguration configuration]
        completionHandler:^(NSRunningApplication *application, NSError *error) {
            dispatch_async(dispatch_get_main_queue(), ^{
                if (error) {
                    NSAlert *alert = [NSAlert new];
                    alert.messageText = [@"无法打开" stringByAppendingString:label];
                    alert.informativeText = error.localizedDescription;
                    [alert beginSheetModalForWindow:self.window completionHandler:nil];
                } else {
                    self.status.stringValue = [@"已打开" stringByAppendingString:label];
                    self.details.stringValue = [application.bundleURL.path isEqualToString:self.preview.path] ?
                        @"要恢复原配置，先退出中文副本，再点击「返回官方 Raycast」。" : url.path;
                }
            });
        }];
}

- (void)openPreview:(id)sender {
    [self openApp:self.preview label:@"中文副本"];
}

- (void)reveal:(id)sender {
    [NSWorkspace.sharedWorkspace activateFileViewerSelectingURLs:@[self.preview]];
}

- (void)openOfficial:(id)sender {
    [self openApp:self.verifiedSource ?: [NSURL fileURLWithPath:OfficialPath isDirectory:YES] label:@"官方 Raycast"];
}

@end

int main(void) {
    @autoreleasepool {
        NSApplication *app = NSApplication.sharedApplication;
        app.activationPolicy = NSApplicationActivationPolicyRegular;
        __attribute__((objc_precise_lifetime)) Launcher *launcher = [Launcher new];
        app.delegate = launcher;
        [app run];
    }
    return 0;
}
