# GAC 手机端开源组件

这里提供 GAC 手机端用到的开源组件、许可、构建脚本和重新链接说明。GAC 通过 EasyTier 建立加密连接。日常使用无需下载开发材料。

## iOS

1. 在手机上打开「关于 GAC → 开源许可」，将本版的应用重链接材料保存到“文件”。无需登录 GAC。请在卸载或 TestFlight 到期前保留一份。
2. 在 [Releases](https://github.com/eug3/gac-mobile-oss/releases) 中找到与手机显示的版本号及构建号一致的标签。下载开源组件 ZIP 和该标签的源代码。两份 ZIP 分别包含应用端编译输入和开源部分，不能跨构建混用。
3. 将开源组件 ZIP 和您导出的应用 ZIP 放在解压出的脚本目录中。先按该标签的校验值核对两份文件，再重新构建并链接。全程在自己的 Mac 上进行，无需上传文件。

### 编译与验证

请使用带 iPhoneOS SDK 的 Xcode、Python 3.9 或更高版本、Rust stable、protoc 和 Rust 的 aarch64-apple-ios 目标。构建时使用 Rust 1.100.0 与 protoc 37.0。以下示例用于 2.0.1（53），其他版本请切换到对应标签。

```sh
python3 relink.py GAC-ios-2.0.1-53.zip OSS-ios-2.0.1-53.zip --out inputs
tar -xzf inputs/components/source/EasyTier-*.tar.gz
# 应用重链接包包含本版 iOS EasyTier 修补补丁，请先应用一次
patch -p1 -d "EasyTier-2d5d1c9ee8538dbed4e3111f4f19e73a279a7d3c" < inputs/application/patches/easytier-ios-route.patch
export EASYTIER_SOURCE="$PWD/EasyTier-2d5d1c9ee8538dbed4e3111f4f19e73a279a7d3c"
export CARGO_TARGET_DIR="$PWD/build"
# 可按需要编辑本地 EasyTier 源文件，保留兼容接口。
bash rebuild-library.sh "$EASYTIER_SOURCE"
python3 relink.py GAC-ios-2.0.1-53.zip OSS-ios-2.0.1-53.zip \
  --lib "$CARGO_TARGET_DIR/aarch64-apple-ios/release/libeasytier_ffi.a" --out rebuilt
xcrun vtool -show-build rebuilt/"GAC.app"/GAC
```

Cargo 按未修改的 Cargo.lock 通过公开的注册表与 Git 获取依赖，保留完整缓存后也可以设置 CARGO_NET_OFFLINE=true。随附 [Rust 依赖索引](licenses/Rust-dependencies.tsv)。应用编译输入省去了调试信息。脚本校验 ZIP、检查最低系统版本并输出未签名的 arm64 应用。签名、调试信息及绝对编译路径可与原包不同。重复测试请另选新的输出目录。

### 安装修改后的应用

在 Xcode 使用自己的开发团队、App ID 和设备生成开发描述文件，使用其允许的 Bundle ID、应用标识及钥匙串访问组。将描述文件放入应用目录，按需同步 Info.plist，先签名所含框架，再用相应权限签名应用。用 Xcode 的 Devices and Simulators 安装。请使用独立测试标识和设备，避免覆盖有待同步照片的安装。不同标识可能影响登录环境和钥匙串共享。开发者的签名证书、描述文件和私钥不随材料提供。

## 许可与来源

- [EasyTier 2.7.2 对应提交](https://github.com/EasyTier/EasyTier/tree/2d5d1c9ee8538dbed4e3111f4f19e73a279a7d3c) 由 EasyTier 贡献者开发，以 [GNU LGPL v3](licenses/LGPL-3.0.txt) 许可。iOS 采用静态链接。您可以修改和替换该库、重新链接应用，并为调试这些修改进行逆向工程。参见 [上游许可证](licenses/EasyTier-LICENSE) 和 [GNU GPL v3](licenses/GPL-3.0.txt)，包括不提供担保的条款。公开组件 ZIP 提供上游 2.7.2 的原样源码与 [清单](scripts/source-inventory.json)（记录了排除的非 iOS 示例配置和上游 Android 签名文件）。GAC 的 iOS 连接修补位于应用重链接包的 `patches/easytier-ios-route.patch`，请按上面步骤应用后再重建。
- 其他组件分别适用其原有许可，见 [原生组件声明](licenses/native/) 及 [组件清单](components.md)。这些条款不改变各自的权利归属。本仓库提供的构建与重链接脚本可供免费使用、修改和再分发。
- 有关版本匹配、早期版本或补领问题，请参阅 [许可及帮助](https://guaishoudejia.com/gac/open-source/)。请勿向公开仓库上传应用端文件、业务资料或账号信息。
