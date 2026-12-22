export const sidebar = [
    // 侧边栏
    {
        text: '技术',
        collapsible: true,
        children: [
            // SidebarItem
            {
                text: '数据结构和算法',
                link: '/skill/DataStructureAndalgorithm/README.md',
                children: [
                    {
                        text: '从数组到栈',
                        link: '/skill/DataStructureAndalgorithm/start.md',
                        children: [],
                    },
                    {
                        text: '队列',
                        link: '/skill/DataStructureAndalgorithm/queue.md',
                    },
                    {
                        text: '双端队列',
                        link: '/skill/DataStructureAndalgorithm/deque.md',
                    },
                    {
                        text: '循环队列',
                        link: '/skill/DataStructureAndalgorithm/loopQueue.md',
                    },
                    {
                        text: '链表',
                        link: '/skill/linkedList/linkedList.md',
                    },
                    {
                        text: '双向链表',
                        link: '/skill/linkedList/DoublyLinkedList.md',
                    },
                    {
                        text: '循环链表',
                        link: '/skill/linkedList/CircularLinkedList.md',
                    },
                    {
                        text: '有序链表',
                        link: '/skill/linkedList/SortedLinkedList.md',
                    },
                    {
                        text: '集合',
                        link: '/skill/set/set.md',
                    },
                    {
                        text: '字典',
                        link: '/skill/dictionaryAndHashTable/dictionary.md',
                    },
                    {
                        text: '散列表',
                        link: '/skill/dictionaryAndHashTable/hashTable.md',
                    },
                    {
                        text: '递归',
                        link: '/skill/recursive/recursive.md',
                    },
                    {
                        text: '递归学习日志',
                        link: '/skill/recursive/recursiveLog.md',
                    },
                    {
                        text: '树',
                        link: '/skill/tree/tree.md',
                    },
                    {
                        text: '二叉堆',
                        link: '/skill/binaryHeap/binaryHeap.md',
                    },
                    {
                        text: '图',
                        link: '/skill/Graph/graph.md',
                    }
                ],
            },
            {
                text: '前端',
                link: '/skill/js/js.md',
                children: [
                    {
                        text: '前端面试题',
                        link: '/skill/js/interview.md'
                    },
                    {
                        text: 'Vue 项目更新后的缓存问题',
                        link: '/skill/js/clean.md',
                        children: [],
                    },
                    {
                        text: '怎么查看本地代理转发后的实际地址？',
                        link: '/skill/js/watchpoxy.md',
                    },
                    {
                        text: 'Vue 2 的 $forceUpdate',
                        link: '/skill/js/forceUpdate.md',
                        children: [],
                    },
                    {
                        text: '在 forEach 中给 item 赋值，原数组会变吗？',
                        link: '/skill/js/aboutForEach.md',
                        children: [],
                    },
                    {
                        text: '用 JavaScript 理解面向切面编程（AOP）',
                        link: '/skill/js/aop.md',
                    },
                    {
                        text: '访问 Vue 2 中以 $ 或 _ 开头的属性',
                        link: '/skill/js/vueabout$.md',
                        children: [],
                    },
                    {
                        text: '浏览器工作原理',
                        link: '/skill/js/howBrowsersWork.md',
                        children: [],
                    },
                ],
            },
            {
                text: '企业微信开发',
                link: '/skill/wecom/',
                children: [
                    {
                        text: '如何配置企业微信本地开发环境？',
                        link: '/skill/wecom/configuration.md',

                    },
                ],
            },
            {
                text: '微信公众号开发',
                children: [
                    {
                        text: '公众号扫码关注与用户信息获取',
                        link: '/skill/wechat/basic.md',
                    },
                ],
            },
            {
                text: 'php',
                link: '/skill/php/',
                children: [
                    {
                        text: 'Laravel 模型关联中的外键',
                        link: '/skill/php/search.md',
                        children: [],
                    },
                    {
                        text: '查看 ThinkPHP 版本',
                        link: '/skill/php/tp.md',
                        children: [],
                    },
                    {
                        text: 'PHP 常用代码片段',
                        link: '/skill/php/basic.md',
                        children: [],
                    },
                ],
            },
            {
                text: 'Java',
                children: [
                    {
                        text: 'Java 学习日志',
                        link: '/skill/java/javaLog.md',
                        children: [],
                    },
                    {
                        text: '复习笔记（上）：语言基础与 Spring 核心',
                        link: '/skill/java/javaBackend01.md',
                        children: [],
                    },
                    {
                        text: '复习笔记（下）：数据层、事务与分布式一致性',
                        link: '/skill/java/javaBackend02.md',
                        children: [],
                    },
                ],
            },
            {
                text: '运维',
                children: [
                    {
                        text: '宝塔面板',
                        link: '/skill/DevOps/btUse.md',
                    },
                ],
            },
            {
                text: 'git',
                children: [
                    {
                        text: 'Git 基本操作',
                        link: '/skill/git/gitBasic.md',
                        children: [],
                    },
                    {
                        text: 'Git 代理设置与推送超时',
                        link: '/skill/git/gitUsePorxy.md',
                        children: [],
                    }
                ],
            },
        ],
    },
    {
        text: 'vibecoding提示词合集',
        collapsible: true,
        children: [
            {
                text: '测试',
                collapsible: true,
                children: [
                    {
                        text: 'Java 项目测试工程师提示词',
                        link: '/vibecoding/testing/javaTestingPrompt.md',
                    },
                ],
            },
        ],
    },
    {
      text:'windows相关',
      collapsible: true,
      children: [
          {
              text: '在 Windows 上校验文件的 MD5 和 SHA-256',
              link:'/windows/checkFIleIntegrity.md'
          },
      ]
    },
    {
        text:'系统架构',
        collapsible: true,
        children: [
            {
                text: '计算机基础学习提纲',
                link:'/systemStructure/init.md'
            },
        ]
    },
    {
        text: 'ai回答问题',
        collapsible: true,
        children: [
            {
                text: '如何提高学习能力',
                link: '/aiQuestion/imporveStudy.md',
            },
        ]
    },
    {
        text: '网络安全',
        collapsible: true,
        children: [
            {
                text: '网络安全',
                link: '/cyberSecurity/networkSecurity.md',
            },
            {
                text: '红队',
                collapsible: true,
                children: [
                    {
                        text: '红队威胁情报',
                        link: '/cyberSecurity/redTeam/RedTeamThreatIntel.md',
                    }
                ]
            },
            {
                text: '进攻性安全简介',
                link: '/cyberSecurity/whatIsOffensiveSecurity.md',
            },
            {
                text: '操作系统安全',
                link: '/cyberSecurity/operatingSystemSecurity.md',
            },
            {
                text: '身份验证绕过',
                link: '/cyberSecurity/AuthenticationBypass.md',
            },
            {
                text: 'Linux 基础知识（一）',
                link: '/cyberSecurity/LinuxFundamentalsPart1.md',
            },
            {
                text: 'Linux 基础知识（二）',
                link: '/cyberSecurity/LinuxFundamentalsPart2.md',
            },
            {
                text: 'Burp Suite 基本使用',
                link: '/cyberSecurity/BurpSuite.md',
            },
            {
                text: 'Nmap 实时主机探测',
                link: '/cyberSecurity/Nmap.md',
            },
            {
                text: 'Netcat 使用笔记',
                link: '/cyberSecurity/netCat.md',
            },
            {
                text: 'Hydra 学习笔记',
                link: '/cyberSecurity/Hydra.md',
            },
            {
                text: '被动侦察',
                link: '/cyberSecurity/PassiveReconnaissance.md',
            },
            {
                text: '子域枚举',
                link: '/cyberSecurity/subdomainEnumeration.md',
            },
            {
                text: '协议和服务器',
                link: '/cyberSecurity/ProtocolsAndServers.md',
            },
            {
                text: 'Metasploit 基本使用',
                link: '/cyberSecurity/Metasploit.md',
            },
            {
                text: 'Web Shell',
                link: '/cyberSecurity/webShell.md',
            },
            {
                text: '如何研究一个问题？',
                link: '/cyberSecurity/exampleResearchQuestion.md',
            },
        ]
    },
    {
        text: '生活',
        collapsible: true,
        children: [
            // SidebarItem
            {
                text: '自言自语',
                link: '/life/',
                children: [],
            },
            {
                text: '整了台 iPad Pro',
                link: '/life/ipad.md',
                children: [],
            },
            {
                text: '杂谈',
                link: '/life/thinks.md',
                children: [],
            },
            {
                text: '寻找',
                link: '/life/seek.md',
            },
            {
                text: '论独立',
                link: '/life/independent.md',
            },
            {
                text: '一些好问题',
                link: '/life/question.md',
            },
            {
                text: '投喂流浪猫',
                link: '/life/strayCat.md',
            },
            {
                text: '第二次投喂流浪猫',
                link: '/life/strayCat2.md',
            },
            {
                text: '第三次投喂流浪猫',
                link: '/life/strayCat3.md',
            },
            {
                text: '第四次投喂流浪猫',
                link: '/life/strayCat4.md',
            },
            {
                text: '流浪猫变家猫',
                link: '/life/strayCatIshomeCat.md',
            },
            {
                text: '小橘拉屎在猫砂盆外面',
                link: '/life/catpoop.md',
            },
            {
                text: '如何提高创造力？',
                link: '/life/HowToImproveCreativity.md',
            },
            {
                text: '关于我',
                link: '/life/aboutMe.md',
            },
            {
                text: '如果失业了，我能做什么？',
                link: '/life/unemployment.md',
            },
            {
                text: '学新东西时，我怎么总觉得自己做不到？',
                link: '/life/thinkMyself.md',
            },
            // // twoTire.md
            {
                text: '卡车的后轴为什么每侧有两个轮胎？',
                link: '/life/twoTire.md',
            },
            // 字符串 - 页面文件路径
            // '/foo/bar.md',
        ],
    },
    {
        text: '学英语',
        collapsible: true,
        children: [
            {
                text: '如何记单词',
                link: '/english/howToRememberTheWords.md',
            },
            {
                text: '学习时遇到的英语单词',
                link: '/english/list1.md',
            },
            {
                text: '总记不住的单词',
                link: '/english/list2.md',
            }
        ]
    },
    {
        text: '阅读',
        collapsible: true,
        children: [
            {
                text: '如何写读书笔记？',
                link: '/read/readNote.md',
            },
            {
                text: '《上瘾》读书笔记',
                link: '/read/hooked.md',
            },
            {
                text: '《硅谷钢铁侠：埃隆·马斯克的冒险人生》摘录',
                link: '/read/ElonReeveMuskBiography.md',
            },
            {
                text: '读《世界尽头的咖啡馆》有感',
                link: '/read/TheCafeattheEndoftheWorld.md',
            },
            {
                text: '《生活的艺术家》摘录',
                link: '/read/artistsOfLife.md',
            },
            {
                text: '《计算机是如何跑起来的》里的石头剪刀布',
                link: '/read/howComputersWork.md',
            },
            {
                text: '《傅雷家书》节选',
                link: '/read/FuLeisletter.md',
            },
            {
                text: '《少有人走的路》读书笔记',
                link: '/read/theRoadLessTraveled.md',
            },{
                text: '《情商：为什么情商比智商更重要》读书笔记',
                link: '/read/EmotionalIIntelligence.md',
            },{
                text: '《人的自我寻求》读书笔记',
                link: '/read/manself.md',
            },



        ]
    },
    {
        text: '娱乐',
        collapsible: true,
        children: [
            // SidebarItem
            {
                text: '饥荒',
                link: '/game/dontStrave.md',
            },
            {
                text: '怀旧游戏机',
                link: 'http://yx.1dly.cn/',
            },
        ],
    },
    {
        text: '树莓派', collapsible: true, children: [
            {
                text: '树莓派常用命令',
                link: '/raspberry/command.md',
            },
            {
                text: '用树莓派点亮发光二极管',
                link: '/raspberry/diode.md',
            },
            {
                text: '在树莓派 4B 上安装 Node.js',
                link: '/raspberry/installNodeJs.md',
            },
        ]
    },
    {
        text: '厨艺入门', collapsible: true, children: [
            {
                text: '挑选食材的几个小窍门',
                link: '/cookingSkills/basic.md',
            },
            {
                text: '我做过的菜',
                link: '/cookingSkills/menu.md',
            },
        ]
    }
]
