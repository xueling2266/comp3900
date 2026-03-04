# Document your edge case here
- To get marks for this section you will need to explain to your tutor:
1) The edge case you identified
2) How you have accounted for this in your implementation


# Edge Case 文档

1) 我识别的边界情况

题目没有明确规定：当数据库里没有学生，或者没有可用于统计的有效整数成绩时，`/stats` 应该返回什么。

2) 我在实现中的处理方式

在 `/stats` 中，我先收集有效的整数成绩。如果没有可用成绩，仍然返回 200，并保持固定的 JSON 结构：

```json
{
	"count": 0,
	"average": null,
	"min": null,
	"max": null
}
```

这样可以避免除零错误，同时让前端始终收到一致的数据结构。在有有效成绩时，再正常计算 `average`、`min`、`max`。