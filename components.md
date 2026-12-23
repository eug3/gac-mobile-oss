# iOS 开源组件

开源包仅提供可再分发的第三方组件。应用对象、应用生成的代码、应用资源和签名均未发布到这个仓库。开源静态库移除了调试信息，含构建路径的少量字面量做了等长去标识化。框架不包含应用开发者签名。重新链接需同时使用本人从对应版本导出的文件。

| 组件 | 版本或来源 | 许可文件 |
| --- | --- | --- |
| EasyTier | 2.6.4 | [LGPL v3](licenses/EasyTier-LICENSE) |
| Expo 与模块 | SDK 58 | [Expo](licenses/native/expo-LICENSE) |
| React Native 与 ReactNativeDependencies | 0.88.2 | [React Native](licenses/native/react-native-LICENSE) |
| Hermes | 260318099.0.5 | [Hermes](licenses/native/hermes-LICENSE) |
| Gesture Handler | 3.5.1 | [许可](licenses/native/react-native-gesture-handler-LICENSE) |
| Reanimated | 4.8.1 | [许可](licenses/native/react-native-reanimated-LICENSE) |
| Safe Area Context | 5.11.1 | [许可](licenses/native/react-native-safe-area-context-LICENSE) |
| Screens | 4.31.0 | [许可](licenses/native/react-native-screens-LICENSE) |
| SVG | 15.16.0 | [许可](licenses/native/react-native-svg-LICENSE) |
| Worklets | 由 Reanimated 引用 | [许可](licenses/native/react-native-worklets-LICENSE) |
| ZXingObjC | [510db5f](https://github.com/zxingify/zxingify-objc/tree/510db5f6ed293bf2f9e1905d3b8268c502f3fb55) | [Apache 2.0](licenses/native/ZXingObjC-COPYING) 与 [声明](licenses/native/ZXingObjC-NOTICE) |

ReactNativeDependencies 含 Boost、double-conversion、fast_float、fmt、Folly、glog 和 SocketRocket，见 [第三方许可原文](licenses/native/)。
