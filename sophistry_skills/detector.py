"""Detection logic for identifying common sophistry patterns in Chinese text."""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
import re
from typing import Any


def normalize_text(text: str) -> str:
    """Normalize whitespace while keeping the original wording intact."""
    return re.sub(r"\s+", " ", text.strip())


@dataclass(frozen=True)
class SophistryRule:
    """Rule describing one sophistry type and how to respond to it."""

    category: str
    sophistry_type: str
    description: str
    countermeasure: str
    response_prompt: str
    patterns: tuple[str, ...]

    def matched_patterns(self, text: str) -> list[str]:
        """Return all regex patterns that matched the input text."""
        matches: list[str] = []
        for pattern in self.patterns:
            if re.search(pattern, text, re.IGNORECASE):
                matches.append(pattern)
        return matches


@dataclass(frozen=True)
class MatchResult:
    """One matched sophistry pattern."""

    category: str
    sophistry_type: str
    description: str
    matched_patterns: tuple[str, ...]
    countermeasure: str
    response_prompt: str
    confidence: float

    def to_dict(self) -> dict[str, Any]:
        """Serialize the match to JSON-friendly data."""
        return {
            "category": self.category,
            "type": self.sophistry_type,
            "description": self.description,
            "matched_patterns": list(self.matched_patterns),
            "countermeasure": self.countermeasure,
            "response_prompt": self.response_prompt,
            "confidence": self.confidence,
        }


@dataclass(frozen=True)
class DetectionReport:
    """Analysis result for one input text."""

    text: str
    findings: tuple[MatchResult, ...]

    @property
    def match_count(self) -> int:
        return len(self.findings)

    @property
    def category_counts(self) -> dict[str, int]:
        return dict(Counter(finding.category for finding in self.findings))

    def to_dict(self) -> dict[str, Any]:
        """Serialize the report to JSON-friendly data."""
        return {
            "text": self.text,
            "match_count": self.match_count,
            "category_counts": self.category_counts,
            "matches": [finding.to_dict() for finding in self.findings],
        }

    def to_text(self) -> str:
        """Render a readable text report."""
        title = [
            "╔══════════════════════════════════════════════════════════════╗",
            "║                    诡辩检测报告                              ║",
            "╚══════════════════════════════════════════════════════════════╝",
            "",
            f'输入文本: "{self.text}"',
            "",
        ]

        if not self.findings:
            title.extend(
                [
                    "检测结果: 未发现明显的高置信诡辩模式",
                    "",
                    "建议:",
                    "- 继续核对概念是否一致",
                    "- 检查论据能否独立支撑结论",
                    "- 追问是否存在偷换论题或虚假预设",
                    "",
                    "═══════════════════════════════════════════════════════════════",
                ]
            )
            return "\n".join(title)

        lines = title
        lines.append(f"检测到 {self.match_count} 种可能的诡辩模式。")
        if self.category_counts:
            category_summary = "，".join(
                f"{category} {count} 项" for category, count in self.category_counts.items()
            )
            lines.append(f"类别分布: {category_summary}")
        lines.append("")

        for index, finding in enumerate(self.findings, start=1):
            patterns = " / ".join(finding.matched_patterns)
            lines.extend(
                [
                    "┌─────────────────────────────────────────────────────────────┐",
                    f"│ [{index}] {finding.sophistry_type}",
                    "├─────────────────────────────────────────────────────────────┤",
                    f"│ 类别: {finding.category}",
                    f"│ 判断说明: {finding.description}",
                    f"│ 触发线索: {patterns}",
                    f"│ 置信度: {finding.confidence:.2f}",
                    "│",
                    f"│ 拆招重点: {finding.countermeasure}",
                    f"│ 反问模板: {finding.response_prompt}",
                    "└─────────────────────────────────────────────────────────────┘",
                ]
            )
            lines.append("")

        lines.extend(
            [
                "═══════════════════════════════════════════════════════════════",
                "使用建议:",
                "1. 优先拆概念，再拆论据，最后拉回原命题。",
                "2. 如果对方持续转移话题，停止跟随其节奏。",
                "3. 需要落地话术时，可结合 cheatsheet 与 examples 中的案例。",
                "═══════════════════════════════════════════════════════════════",
            ]
        )
        return "\n".join(lines)


DEFAULT_RULES: tuple[SophistryRule, ...] = (
    SophistryRule(
        category="概念类",
        sophistry_type="假痴不癫（模糊概念）",
        description="故意使用范围模糊或边界不清的词，让对方默认接受宽泛解释。",
        countermeasure="要求对方把关键词说清楚，并给出可以验证的标准。",
        response_prompt="你这里说的关键词具体指什么？判断标准是什么？",
        patterns=(
            r"买一送一",
            r".*半价.*",
            r".*×日.*游",
            r".*免费.*但.*",
        ),
    ),
    SophistryRule(
        category="概念类",
        sophistry_type="浑水摸鱼（混淆概念）",
        description="把相似但不同的概念混在一起，借此偷渡结论。",
        countermeasure="把相邻概念拆开，要求逐个定义并区分。",
        response_prompt="你把哪两个概念当成一回事了？它们的边界分别是什么？",
        patterns=(
            r"定金",
            r"订金",
            r".*等于.*",
            r".*本质上都一样.*",
        ),
    ),
    SophistryRule(
        category="概念类",
        sophistry_type="瞒天过海（偷换概念）",
        description="论证过程中悄悄替换关键词含义，导致前后命题不是一回事。",
        countermeasure="锁定原始定义，指出前后两个含义并不相同。",
        response_prompt="你前后说的其实不是同一个意思，请按原定义重新论证。",
        patterns=(
            r"影响别人.*不影响你",
            r".*别人.*",
            r".*换句话说.*",
        ),
    ),
    SophistryRule(
        category="概念类",
        sophistry_type="随心所欲（肆意曲解）",
        description="故意脱离原句语境，按对自己有利的意思重新解释。",
        countermeasure="还原语境，明确原话适用的场景和限制。",
        response_prompt="原句讨论的语境是什么？你现在的解释为什么没有脱离原语境？",
        patterns=(
            r"工作.*不.*吸烟",
            r"吸烟.*不.*工作",
            r".*不是这个意思.*其实.*",
        ),
    ),
    SophistryRule(
        category="判断类",
        sophistry_type="含糊其词（模糊判断）",
        description="用含糊评价代替明确判断，让观点看似成立却无法检验。",
        countermeasure="追问量化标准、比较对象和适用条件。",
        response_prompt="你说的“好”“差”“不远”具体到什么程度？和谁比？",
        patterns=(
            r"一把好手",
            r"嘴不严",
            r"邻近.*",
            r"一步之遥",
            r".*差不多.*",
        ),
    ),
    SophistryRule(
        category="判断类",
        sophistry_type="闪烁其词（回避表态）",
        description="通过含混措辞拖延承诺，避免给出可检验结论。",
        countermeasure="把问题收束成可回答的是非题或条件题。",
        response_prompt="请直接回答结论：是、不是，还是满足什么条件才成立？",
        patterns=(
            r".*看.*情况",
            r".*再.*说",
            r".*以后再谈.*",
        ),
    ),
    SophistryRule(
        category="判断类",
        sophistry_type="无中生有（虚假隐含）",
        description="把未经证明的前提伪装成常识或共识。",
        countermeasure="把隐含前提单独拎出来，要求先证明前提。",
        response_prompt="你默认了哪个前提？这个前提的证据在哪里？",
        patterns=(
            r".*大家都知道.*",
            r".*显然.*",
            r".*不言而喻.*",
        ),
    ),
    SophistryRule(
        category="推理类",
        sophistry_type="假途售奸（错误三段论）",
        description="论证形式看起来完整，但中项、前提或结论衔接不成立。",
        countermeasure="拆成前提一、前提二、结论三步，逐一检查能否推出。",
        response_prompt="请把你的前提和结论拆开说，哪一步保证一定能推出？",
        patterns=(
            r".*是.*，.*是.*，所以.*",
            r".*因为.*所以.*",
        ),
    ),
    SophistryRule(
        category="推理类",
        sophistry_type="是非无度（自相矛盾）",
        description="在同一论域里同时主张相反命题，让自己始终立于不败之地。",
        countermeasure="把矛盾的两句话并列出来，要求二选一。",
        response_prompt="你现在同时主张了相反结论，请明确保留哪一个？",
        patterns=(
            r".*可以.*也可以.*",
            r".*既.*又不.*",
        ),
    ),
    SophistryRule(
        category="推理类",
        sophistry_type="模棱两可（不明确表态）",
        description="把多个互斥可能并列罗列，制造“我都说到了”的错觉。",
        countermeasure="限定论题、时间和前提，迫使其做出单一判断。",
        response_prompt="在同一前提下，你最终主张的是哪一种情况？",
        patterns=(
            r".*也许.*也许.*",
            r".*可能.*可能.*",
        ),
    ),
    SophistryRule(
        category="论题类",
        sophistry_type="胡搅蛮缠（混淆论题）",
        description="把“能不能批评”偷换成“你行不行”，把论证对象转成人。",
        countermeasure="拒绝资格转移，要求只讨论原命题。",
        response_prompt="现在讨论的是观点是否成立，不是发言者是否完美。",
        patterns=(
            r"你行你上",
            r"你.*不如.*",
            r"你自己先做到再说",
        ),
    ),
    SophistryRule(
        category="论题类",
        sophistry_type="东拉西扯（转移论题）",
        description="不回应当前问题，而是把对话拖向别的话题。",
        countermeasure="复述原问题，拒绝开启无关支线。",
        response_prompt="我们先把原问题答完：你对当前命题的直接回答是什么？",
        patterns=(
            r".*不说.*说.*",
            r".*先不谈这个.*",
            r".*你怎么不说.*",
        ),
    ),
    SophistryRule(
        category="论题类",
        sophistry_type="偷梁换柱（偷换论题）",
        description="把原命题替换成更容易防守或更容易攻击的新命题。",
        countermeasure="把原命题完整重复一遍，要求对方正面回应。",
        response_prompt="我问的是原命题，不是你替换后的版本，请回到原句。",
        patterns=(
            r".*块钱.*还想.*",
            r".*你的意思不就是.*",
        ),
    ),
    SophistryRule(
        category="推不出类",
        sophistry_type="众口铄金（以人为据）",
        description="用“很多人都这么说”来替代事实依据。",
        countermeasure="要求给出独立证据，而不是人数或态度。",
        response_prompt="就算很多人这么说，也不能代替证据。你的事实依据是什么？",
        patterns=(
            r"大家.*都.*",
            r"所有人.*",
            r".*公认.*",
        ),
    ),
    SophistryRule(
        category="推不出类",
        sophistry_type="假虎张威（滥用权威）",
        description="把权威身份当成结论正确的充分理由。",
        countermeasure="区分“谁说的”和“为什么对”，要求展示论证链。",
        response_prompt="权威意见可以参考，但不能替代论证。请给出理由和证据。",
        patterns=(
            r"领导.*",
            r"专家说.*",
            r"书上.*",
            r"老师都说.*",
        ),
    ),
    SophistryRule(
        category="推不出类",
        sophistry_type="恶言泼语（人身攻击）",
        description="攻击说话者身份、能力或动机，回避观点本身。",
        countermeasure="拒绝接招，只要求对方针对命题本身给出论证。",
        response_prompt="请只针对观点，不要改成人身评价。你的反驳理由是什么？",
        patterns=(
            r"你懂什么",
            r"你.*算.*",
            r"键盘侠",
            r"你这种人",
        ),
    ),
    SophistryRule(
        category="推不出类",
        sophistry_type="借风使船（诉诸感情）",
        description="利用同情、恐惧或愧疚情绪，代替有效论证。",
        countermeasure="承认情绪处境，但把判断标准拉回事实和规则。",
        response_prompt="处境值得同情，但结论仍要看事实和规则。证据在哪里？",
        patterns=(
            r"上有老.*下有小",
            r"不容易",
            r".*你忍心.*",
        ),
    ),
    SophistryRule(
        category="其他类",
        sophistry_type="轻动干戈（轻率概括）",
        description="由少量样本直接推广到整体结论。",
        countermeasure="追问样本量、范围和反例，指出以偏概全。",
        response_prompt="你这个结论基于多少样本？有没有明显反例？",
        patterns=(
            r"男人.*都.*",
            r"女人.*都.*",
            r"所有.*都.*",
            r".*总是.*",
        ),
    ),
    SophistryRule(
        category="其他类",
        sophistry_type="树上开花（虚假预设）",
        description="在问题里预先埋入未经承认的前提，让回答者被迫接招。",
        countermeasure="先否定题目里的预设，再决定是否继续回答。",
        response_prompt="这个问题先预设了某件事为真，但这个前提并未成立。",
        patterns=(
            r"你还.*吗",
            r"为什么.*不.*",
            r"你什么时候停止.*",
        ),
    ),
    SophistryRule(
        category="其他类",
        sophistry_type="生拉硬扯（不当类比）",
        description="只抓住表面相似，就把本质不同的情况硬拉到一起。",
        countermeasure="指出关键差异，说明类比失效的地方。",
        response_prompt="你这个类比忽略了哪些关键差异？差异会不会影响结论？",
        patterns=(
            r"就像.*一样",
            r"好比.*",
            r".*跟.*没区别.*",
        ),
    ),
)


class SophistryDetector:
    """Detector for common sophistry patterns."""

    def __init__(self, rules: tuple[SophistryRule, ...] | None = None):
        self.rules = rules or DEFAULT_RULES

    def detect(self, text: str) -> list[MatchResult]:
        """Detect sophistry patterns in text."""
        normalized_text = normalize_text(text)
        findings: list[MatchResult] = []

        for rule in self.rules:
            matched_patterns = rule.matched_patterns(normalized_text)
            if not matched_patterns:
                continue

            confidence = min(0.95, 0.56 + (len(matched_patterns) - 1) * 0.12)
            findings.append(
                MatchResult(
                    category=rule.category,
                    sophistry_type=rule.sophistry_type,
                    description=rule.description,
                    matched_patterns=tuple(matched_patterns),
                    countermeasure=rule.countermeasure,
                    response_prompt=rule.response_prompt,
                    confidence=round(confidence, 2),
                )
            )

        findings.sort(key=lambda item: (-item.confidence, item.category, item.sophistry_type))
        return findings

    def analyze(self, text: str) -> DetectionReport:
        """Analyze text and return a structured report."""
        normalized_text = normalize_text(text)
        return DetectionReport(text=normalized_text, findings=tuple(self.detect(normalized_text)))

    def list_types(self) -> dict[str, list[str]]:
        """Return all supported sophistry types grouped by category."""
        grouped: dict[str, list[str]] = {}
        for rule in self.rules:
            grouped.setdefault(rule.category, []).append(rule.sophistry_type)
        return grouped
