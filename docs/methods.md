# Methods

How the numbers were tested, with the assumptions behind each formula. The code is in [`src/youthlifestyle`](../src/youthlifestyle). The interactive page uses the same formulas.

1. [Points or percent?](#1-points-or-percent)
2. [How sure is a percentage?](#2-how-sure-is-a-percentage)
3. [Do two groups differ?](#3-do-two-groups-differ)
4. [From rates to people](#4-from-rates-to-people)
5. [Limits](#5-limits)

## 1. Points or percent?

A share goes from $`p_0`$ to $`p_1`$. The change can be given in two ways:

```math
\text{points: } p_1 - p_0, \qquad \text{percent: } \frac{p_1}{p_0} - 1 .
```

![Alcohol and stress](../figures/two_changes.svg)

*Left: Gallup. Right: Deloitte.*

Among young US adults, drinking fell from 72% to 50%. That is 22 points, or 31%. Both are correct. Percent sounds larger and grows without limit when $`p_0`$ is small, so a careful text gives both shares.

## 2. How sure is a percentage?

Of $`n`$ people who answer, a share $`\hat p`$ says yes. Assume a simple random sample. The **Wilson interval** contains every true share $`p`$ for which this result is not surprising:

```math
(\hat p - p)^2 \le z^2 \, \frac{p(1-p)}{n}, \qquad z = 1.96 \text{ for } 95\%.
```

Solving the quadratic equation gives

```math
\frac{1}{1 + z^2/n} \left( \hat p + \frac{z^2}{2n} \pm z \sqrt{\frac{\hat p (1 - \hat p)}{n} + \frac{z^2}{4n^2}} \right).
```

It stays between 0 and 1 and works for small samples. Real surveys use weights and quotas. Their **design effect** $`d`$ makes them only as precise as a random sample of $`n/d`$ people. Reports seldom give it, so the intervals here use $`d = 1`$ and are a lower limit of the uncertainty.

![Shares with 95% intervals](../figures/margins.svg)

*Gallup itself gives a margin of 4 points for its 1,200 interviews, more than the 2.8 points of a simple random sample. This corresponds to a design effect of about 2.*

## 3. Do two groups differ?

Two separate groups gave the shares $`p_1`$ and $`p_2`$, with Wilson intervals $`(l_1, u_1)`$ and $`(l_2, u_2)`$. **Newcombe's interval** for the difference $`p_1 - p_2`$ is

```math
\left( d - \sqrt{(p_1 - l_1)^2 + (u_2 - p_2)^2}, \;\; d + \sqrt{(u_1 - p_1)^2 + (p_2 - l_2)^2} \right), \qquad d = p_1 - p_2.
```

If it contains zero, the data do not show which group is higher. The groups must consist of different people: two answers to the same question from the same people cannot be compared this way.

**Example.** 34% of 14,384 Gen Z and 30% of 8,211 Millennials are often stressed. The interval is 2.7 to 5.3 points, so the difference is not chance. It could still have other reasons than the generation, for example age: people of the same age in earlier years were not asked.

## 4. From rates to people

A rate of $`k`$ per 100,000 in a population $`N`$ means $`k N / 100\,000`$ people. India has 0.3 to 0.75 psychiatrists per 100,000 people, which is between 4,400 and 11,100 for 1,474 million. The WHO benchmark of 3 would need about 44,000.

## 5. Limits

- This is a **desk survey**. It collects what others published. Nobody was interviewed for it.
- Many figures come from companies that sell something related. The source is always named.
- Most reports do not publish their data, so weights, question wording and response rates could not be looked at.
- People do not always tell a survey the truth about alcohol, stress or money.
- Nothing here is medical advice. In India, the free helpline Tele-MANAS (14416) offers support for mental health at any time.
