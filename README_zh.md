# CGI HTTP Server

![license](https://img.shields.io/github/license/uncle-lv/cgi-http-server)  ![stars](https://img.shields.io/github/stars/uncle-lv/cgi-http-server)  ![issues](https://img.shields.io/github/issues/uncle-lv/cgi-http-server)  ![fork](https://img.shields.io/github/forks/uncle-lv/cgi-http-server)  ![platform](https://img.shields.io/badge/platform-only%20linux-orange)

[中文](https://github.com/uncle-lv/cgi-http-server/blob/main/README_zh.md) | [英文](https://github.com/uncle-lv/cgi-http-server/blob/main/README.md)

一个参考自tiny-httpd、使用了[libev](http://software.schmorp.de/pkg/libev)、[http-parser](https://github.com/nodejs/http-parser)、[hashmap](https://github.com/tidwall/hashmap.c)、[log.c](https://github.com/rxi/log.c)等第三方库进行了功能增强的CGI Web Server。它可以帮助你大致地了解Web Server的工作原理。

## 已实现的功能

- [x] HTTP请求的解析与封装
- [x] GET、POST请求处理
- [x] 支持CGI协议
- [x] 日志输出

## 使用

1.安装libev、Python3
```bash
sudo apt install -y build-essential libev-dev python3
```

2.将项目代码拉取到本地
```bash
git clone https://github.com/uncle-lv/cgi-http-server.git
```

3.进入`src`目录，使用`make`命令构建项目
```bash
make
```

4、运行服务器（端口号是可选参数）
```bash
./bin/server {port}
```

<br>

> 与tiny-httpd类似，cgi http server也提供了`/index.html`、`/login.html`等几个url路由供使用者测试。
> 
> CGI脚本需要有执行权限。

> **关于 Python 3.13+ 的说明：** Python 3.13 起已移除 `cgi` 与 `cgitb` 模块（PEP 594）。因此示例脚本 `www/cgi-bin/hello.cgi` 已不再导入 `cgi`/`cgitb`，改为使用标准库 `urllib.parse` 解析表单数据，且 shebang 指向 `python3`。如果你自行编写 CGI 脚本，在 Python 3.13+ 上请避免使用已被移除的 `cgi` 模块。

## 代码结构

```
src
├── hashmap.c
├── hashmap.h
├── http_parser.c
├── http_parser.h
├── http_request.c
├── http_request.h
├── log.c
├── log.h
├── Makefile
├── bin
│   └── server
└── server.c
```

阅读源码请重点阅读http_request.*和server.c，其余文件皆为第三方库。

[hashmap](https://github.com/tidwall/hashmap.c)：一个C语言实现的hashmap。

[http_parser](https://github.com/nodejs/http-parser)：C语言实现http请求/响应解析库。

[log.c](https://github.com/rxi/log.c)：C99实现的一个简单日志库。

## 贡献

期待来自你的issue或pull request。

## 其他

**也许**会在后续计划中实现完整的HTTP/1.0与CGI/1.1协议。

## 协议

[MIT](https://github.com/uncle-lv/cgi-http-server/blob/main/LICENSE)

## 鸣谢

- [tiny-httpd](http://tinyhttpd.sourceforge.net)
- [libev](http://software.schmorp.de/pkg/libev)
- [http-parser](https://github.com/nodejs/http-parser)
- [hashmap](https://github.com/tidwall/hashmap.c)
- [bjoern](https://github.com/jonashaag/bjoern)
- [log.c](https://github.com/rxi/log.c)

