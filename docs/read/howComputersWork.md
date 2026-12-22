# 《计算机是如何跑起来的》里的石头剪刀布

书中用 VBScript 实现了一个石头剪刀布小游戏。我在 Windows 10 上的运行步骤如下。

1. 新建一个扩展名为 `.vbs` 的文件。
2. 复制下面的代码，选择 ANSI 编码并保存。
3. 双击文件运行。

```vbs
Dim gesture(2)
gesture(0) = "石头"
gesture(1) = "剪刀"
gesture(2) = "布"
wins = 0
Randomize
MsgBox "石头剪刀布游戏 v1 by Justice"
For i = 1 To 5
  user = CInt(InputBox("0:石头、1：剪刀、2：布"))
  computer = CInt(Rnd *2)
  s="玩家："&gesture(user) &"计算机："&gesture(computer)
  If user = computer Then
    MsgBox s&"...平局！"
  ElseIf computer=(user+1) Mod 3 Then
    MsgBox s & "玩家获胜！"
    wins = wins+1
  Else
    MsgBox s &"计算机获胜"
  End If
Next

MsgBox "玩家获胜次数："& wins
```
