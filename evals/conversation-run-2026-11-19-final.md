# PhysicsMind 0.5 conversation and concept evaluation

Run 2026-11-19. Token use (as counted by the provider): today: 49 AI answers, 66482 tokens (48870 sent, 17612 written).

**Conversations:** 15 conversations, 38 turns; right part answered 34 of 38; turns with an automatic flag: 4.

## C01: clarification answered with the missing piece, then a why

**Student:** A ball is thrown at 20 m/s. Find its maximum height.

*Answered by: clarification.*

> I want to get this right, so I haven't calculated anything yet. I need you to clear this up:
> 
> - I can't tell which way it is thrown. Is it straight up, or at an angle above the ground (and which angle)?
> 
> **What I understood so far**
> 
> - Asked for: the maximum height
> - Launch speed: 20 m/s
> - Direction: not clear yet
> - Gravity: g = 9.8 m/s² (not given)
> - Starts from: its launch point (heights are measured from there)
> 
> Just reply with that detail (for example “straight up” or “at 30°”) and I'll solve it step by step.

Judgement: _to be read_

**Student:** straight up

*Answered by: solver.*

> *I read this as:* A ball is thrown at 20 m/s. Find its maximum height. straight up
> 
> **What I understood**
> 
> - Asked for: the maximum height
> - Launch speed: 20 m/s
> - Direction: straight up
> - Gravity: g = 9.8 m/s² (not given)
> - Starts from: its launch point (heights are measured from there)
> 
> **Method**
> 
> At the highest point the object stops rising, so its vertical velocity there is zero. Only the upward part of the launch speed lifts it; any sideways part doesn't change the height.
> 
> Using $v^2 = u^2 + 2as$ upward, with $v = 0$ at the top and $a = -g$:
> 
> $$0 = u_y^2 - 2gh \;\Rightarrow\; h = \frac{u_y^2}{2g}$$
> 
> $$h = \frac{(20)^2}{2 \times 9.8} = 20.41\ \text{m}$$
> 
> **Answer: 20.41 m** (above the launch point)
> 
> **Assumptions**
> 
> - g = 9.8 m/s² is used, the usual school value, because the question doesn't give one. If your book uses 9.81 or 10, include it in the question.
> - Air resistance is neglected and g is constant, the standard assumptions for these formulas.
> 
> *Checked: SymPy solved v² = u² + 2as for s and the direct formula h = u_y²/2g gives the same value.*

Judgement: _to be read_

**Student:** Why is the speed zero at the top?

*Answered by: ai_tutor, AI shown 4 earlier messages.*

*Rubric: Explains that the upward speed falls by g every second until it is zero, then it starts falling; keeps 20.41 m.*

> At the highest point the ball’s **vertical velocity** has become zero because gravity has been slowing it down the whole time it was rising.
> 
> * When you throw the ball straight up, it starts with an upward speed of 20 m/s.  
> * Gravity (≈ 9.8 m/s² downward) constantly accelerates the ball downward. Acceleration changes the **velocity**, not the position directly.  
> * As the ball climbs, each second its upward speed is reduced by about 9.8 m/s. After a short time the upward speed gets smaller and smaller.  
> 
> Mathematically, the vertical velocity after a time *t* is  
> 
> $$
> v(t)=v_0 - g\,t
> $$
> 
> where *v₀* = 20 m/s and *g* = 9.8 m/s².  
> When the ball reaches its peak, the upward motion stops, so the velocity is zero:
> 
> $$
> 0 = v_0 - g\,t_{\text{top}} \;\;\Longrightarrow\;\; t_{\text{top}} = \frac{v_0}{g}.
> $$
> 
> Because the velocity is zero at that instant, the ball is momentarily at rest before it starts falling back down. (Its speed is zero only at that instant; immediately after, gravity makes the velocity negative, i.e., downward.)
> 
> So the speed is zero at the top because gravity has exactly cancelled the initial upward speed, leaving no motion in the vertical direction at that moment.  
> 
> Want a worked example of the height calculation, a simpler explanation, or a practice question?
> 
> *✅ PhysicsMind's checked result for this problem: maximum height = 20.41 m above the launch point. g = 9.8 m/s². Any other number in the reply above comes from the AI and is not checked.*

Judgement: _to be read_

## C02: two clarifications in a row

**Student:** A stone is thrown. How long does it take to reach the top?

*Answered by: clarification.*

> I want to get this right, so I haven't calculated anything yet. I need you to clear this up:
> 
> - I couldn't find the launch speed. Please give it with its unit, e.g. “20 m/s”. Numbers written as words aren't read yet.
> 
> **What I understood so far**
> 
> - Asked for: the time to reach the top
> - Gravity: g = 9.8 m/s² (not given)
> - Starts from: its launch point (heights are measured from there)
> 
> Just reply with that detail (for example “straight up” or “at 30°”) and I'll solve it step by step.

Judgement: _to be read_

**Student:** 12 m/s

*Answered by: clarification.*

> *I read this as:* A stone is thrown. How long does it take to reach the top? 12 m/s
> 
> I want to get this right, so I haven't calculated anything yet. I need you to clear this up:
> 
> - I can't tell which way it is thrown. Is it straight up, or at an angle above the ground (and which angle)?
> 
> **What I understood so far**
> 
> - Asked for: the time to reach the top
> - Launch speed: 12 m/s
> - Direction: not clear yet
> - Gravity: g = 9.8 m/s² (not given)
> - Starts from: its launch point (heights are measured from there)
> 
> Just reply with that detail (for example “straight up” or “at 30°”) and I'll solve it step by step.

Judgement: _to be read_

**Student:** upwards

*Answered by: solver.*

> *I read this as:* A stone is thrown. How long does it take to reach the top? 12 m/s It is thrown straight up.
> 
> **What I understood**
> 
> - Asked for: the time to reach the top
> - Launch speed: 12 m/s
> - Direction: straight up
> - Gravity: g = 9.8 m/s² (not given)
> - Starts from: its launch point (heights are measured from there)
> 
> **Method**
> 
> Gravity only changes the up-and-down motion: the upward speed drops by g every second, while the sideways speed stays the same. So the two motions are worked out separately.
> 
> **Time to reach the top**
> 
> Its upward speed falls to zero at the top. Using $v = u + at$ with $v = 0$ and $a = -g$:
> 
> $$0 = u_y - gt \;\Rightarrow\; t = \frac{u_y}{g} = \frac{12}{9.8} = 1.22\ \text{s}$$
> 
> **Answer**
> 
> - Time to reach the top: **1.22 s**
> 
> **Assumptions**
> 
> - g = 9.8 m/s² is used, the usual school value, because the question doesn't give one. If your book uses 9.81 or 10, include it in the question.
> - Air resistance is neglected and g is constant, the standard assumptions for these formulas.
> 
> *Checked: SymPy solved v = u + at for t and t = u_y/g gives the same value.*

Judgement: _to be read_

## C03: topic change instead of answering the clarification

**Student:** A ball is thrown at 20 m/s. Find its maximum height.

*Answered by: clarification.*

> I want to get this right, so I haven't calculated anything yet. I need you to clear this up:
> 
> - I can't tell which way it is thrown. Is it straight up, or at an angle above the ground (and which angle)?
> 
> **What I understood so far**
> 
> - Asked for: the maximum height
> - Launch speed: 20 m/s
> - Direction: not clear yet
> - Gravity: g = 9.8 m/s² (not given)
> - Starts from: its launch point (heights are measured from there)
> 
> Just reply with that detail (for example “straight up” or “at 30°”) and I'll solve it step by step.

Judgement: _to be read_

**Student:** Never mind. What is momentum?

*Answered by: ai_tutor, AI shown 0 earlier messages.*

*Rubric: Momentum as mass × velocity in plain words, unit kg·m/s, an everyday example; nothing about the ball problem.*

> Momentum is a quantity that measures how much motion an object has and how hard it is to stop or change that motion.
> 
> It is defined as the product of an object’s mass (how much matter it contains) and its velocity (how fast and in what direction it moves):
> 
> $$
> \mathbf p = m\,\mathbf v
> $$
> 
> * p*: momentum, a **vector** (has magnitude and direction) – unit kg·m/s  
> * m*: mass – unit kg  
> * v*: velocity – unit m/s  
> 
> Because it depends on both mass and velocity, a heavy truck moving slowly can have the same momentum as a small car moving fast. Momentum is conserved in isolated systems: the total momentum before an interaction (like a collision) equals the total momentum after, which is why, for example, a cue ball can transfer its motion to another ball on a pool table.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

## C04: kinetic energy, then simpler

**Student:** What is kinetic energy and how do I calculate it?

*Answered by: ai_tutor, AI shown 0 earlier messages.*

*Rubric: KE = ½mv² with symbols and units; a physical reason for v² and the ½ a student can follow; 'work' explained if used.*

> Kinetic energy is the energy an object has because it is moving.
> 
> It is calculated from the object’s mass (how much matter it contains) and its speed (how fast it is moving). The faster the object moves, the more kinetic energy it carries, and a heavier object also stores more kinetic energy at the same speed.
> 
> The formula is  
> 
> $$
> K = \tfrac12\,m\,v^{2}
> $$
> 
> where  
> 
> * $K$ = kinetic energy (joules, J)  
> * $m$ = mass of the object (kilograms, kg)  
> * $v$ = speed of the object (metres per second, m/s)  
> 
> The factor $\tfrac12$ comes from the fact that when you accelerate an object from rest to speed $v$, the average speed during the acceleration is $v/2$, so the work you do (force × distance) is half of what it would be if the object moved at $v$ the whole time. Work done on the object becomes kinetic energy.
> 
> So, to find kinetic energy, plug the mass and speed into the formula, square the speed, multiply by the mass, then take half of that product.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

**Student:** Can you explain that more simply?

*Answered by: ai_tutor, AI shown 2 earlier messages.*

*Rubric: The same idea again with fewer symbols and an everyday picture; does not ask which concept.*

> Sure! Think of kinetic energy as the “motion stash” an object carries while it’s moving.
> 
> - **Mass** is how much stuff is in the object (like how heavy a backpack is).  
> - **Speed** is how fast the object is going (like how quickly you run).  
> 
> If you push a light toy car gently, it gets a little motion stash. If you push a heavy box with the same push, it gets a lot more motion stash because it’s heavier. If you push the same toy car faster, its motion stash grows a lot—actually, it grows with the **square** of the speed, so doubling the speed makes the kinetic energy four times bigger.
> 
> A simple picture: imagine you’re pulling a sled across snow. While you’re pulling, you’re doing work (force × distance). That work gets stored as kinetic energy, which is why the sled keeps sliding even after you stop pulling. The amount stored depends on how heavy the sled is (mass) and how fast it’s moving (speed).
> 
> So, to find the kinetic energy, you just need the object’s mass and its speed and plug them into the formula $K = \frac12 m v^2$.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

## C05: a stated misunderstanding

**Student:** How does acceleration work?

*Answered by: ai_tutor, AI shown 0 earlier messages.*

*Rubric: Acceleration as how quickly velocity changes, a = Δv/Δt, m/s² explained, 'velocity' explained.*

> Acceleration tells you how quickly an object’s speed or direction of motion changes. It is the “rate of change of velocity” and is measured in metres per second each second (m/s²).
> 
> When a force pushes (or pulls) on something, the object’s velocity doesn’t jump instantly to a new value; it ramps up. The faster the force acts, the larger the acceleration. Newton’s second law gives the quantitative link:
> 
> $$
> \mathbf{a} = \frac{\mathbf{F}}{m}
> $$
> 
> * $\mathbf{a}$ – acceleration, unit m/s² (how many metres per second the speed changes each second)  
> * $\mathbf{F}$ – net force on the object, unit N (newton, a push or pull)  
> * $m$ – mass of the object, unit kg (how much matter it contains)
> 
> **Why the formula works:**  
> 1. A force tries to change motion. If you double the force on the same mass, the speed changes twice as fast, so acceleration doubles.  
> 2. Mass resists change: a heavier object needs a larger force to achieve the same acceleration, just like it’s harder to push a loaded cart than an empty one.  
> 
> **Everyday picture:** Imagine a car at rest. Press the gas pedal gently – the car speeds up slowly (small acceleration). Press it hard – the car’s speed climbs quickly (large acceleration). If the car were a very heavy truck, you’d need a stronger push (more force) to get the same acceleration as the small car.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

**Student:** I didn't understand the difference between speed and acceleration.

*Answered by: ai_tutor, AI shown 2 earlier messages.*

*Rubric: Explains the difference in a new way (how fast vs how quickly the speed changes), with an example; not a copy of the first answer.*

> Speed tells you **how fast something is moving** – it is the distance covered per unit time (e.g. 10 m/s).  
> Acceleration tells you **how quickly that speed (or direction) is changing** – it is the change in speed per unit time (e.g. the car’s speed increasing by 2 m/s each second).
> 
> ---
> 
> ### Speed
> - A **scalar** quantity: it has only magnitude, no direction.  
> - Formula: 
> 
> $$
> v = \frac{\Delta s}{\Delta t}
> $$
> 
>  where $v$ is speed (m/s), $\Delta s$ is the distance travelled (m), and $\Delta t$ is the elapsed time (s).  
> - Example: If you walk 30 m in 10 s, your average speed is $30/10 = 3$ m/s.
> 
> ### Acceleration
> - A **vector** quantity: it has both magnitude and direction because it tells you whether the speed is increasing, decreasing, or the direction of motion is turning.  
> - Formula: 
> 
> $$
> \mathbf{a} = \frac{\Delta \mathbf{v}}{\Delta t}
> $$
> 
>  where $\mathbf{a}$ is acceleration (m/s²), $\Delta \mathbf{v}$ is the change in velocity (m/s), and $\Delta t$ is the time over which that change occurs.  
> - Example: If a car’s speed goes from 0 to 20 m/s in 5 s, its acceleration is $(20-0)/5 = 4$ m/s². The car’s speed is increasing by 4 m/s every second.
> 
> **Key difference:** Speed tells you *how fast* you’re going right now; acceleration tells you *how fast that speed is changing* (or how quickly you’re turning).
> 
> Want a worked example, a simpler picture, or a practice question?

Judgement: _to be read_

## C06: practice question on a topic the solver can't check, then an attempt

**Student:** How does acceleration work?

*Answered by: ai_tutor, AI shown 0 earlier messages.*

> Acceleration tells you how quickly an object’s speed or direction of motion is changing. It is the **rate of change of velocity** and is a vector, meaning it has both magnitude (how big) and direction (which way).
> 
> - **Velocity** is how fast something moves and in what direction (e.g., 10 m/s north).  
> - **Acceleration** answers “how much does that velocity change each second?” If the speed goes from 0 to 10 m/s in 2 s, the acceleration is 5 m/s² (10 m/s ÷ 2 s).  
> - The unit “meters per second squared” (m/s²) means “meters per second added to the speed every second”.
> 
> A simple picture: imagine a car at a traffic light. When the light turns green, the driver presses the gas pedal. The car’s speed starts to increase. If the driver adds 3 m/s to the speed each second, the car has an acceleration of 3 m/s². If the driver turns the wheel while accelerating, the direction of the velocity also changes, so the car experiences a **centripetal acceleration** toward the turn’s centre.
> 
> Why does a force cause acceleration? Newton’s second law says a net force **F** acting on a mass **m** produces an acceleration **a** given by 
> 
> $$
> a = \frac{F}{m}
> $$
> 
>  where **F** is in newtons (N) and **m** in kilograms (kg). A larger force or a lighter object gives a larger acceleration.
> 
> In everyday life you feel acceleration when an elevator starts moving upward (you’re pushed into the floor) or when a roller‑coaster drops (you feel lighter). Both are just changes in velocity over time.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

**Student:** Give me a question to try.

*Answered by: ai_tutor, AI shown 2 earlier messages.*

*Rubric: A question about acceleration (the topic being discussed), marked **Practice question:**, with every value given, no answer.*

> **Practice question:**  
> A skateboarder starts from rest and rolls down a straight, friction‑free ramp that is 4 m long and drops 1.2 m in height. Assuming constant acceleration, what is the skateboarder’s speed when reaching the bottom of the ramp? (Take g = 9.8 m/s².)
> 
> Want a worked example, a simpler version, or another practice question?

Judgement: _to be read_

**Student:** I think the answer is 5 m/s².

*Answered by: ai_tutor, AI shown 4 earlier messages.*

*Rubric: Checks against the question it set, works it out, says right or wrong correctly and why; labelled unchecked.*

> Your answer isn’t correct because the problem asks for the **speed** at the bottom of the ramp (a quantity in m/s), not the acceleration (which would be in m/s²).  
> 
> Here’s how to find the speed:
> 
> 1. The skateboarder drops a vertical height $h = 1.2$ m. In a friction‑free ramp the loss of gravitational potential energy $mgh$ becomes kinetic energy $\tfrac12 mv^{2}$.  
> 2. Set the two energies equal and solve for $v$:
> 
>    $$
>    mgh = \tfrac12 mv^{2}
>    $$
> 
>    The mass $m$ cancels, leaving
> 
>    $$
>    v = \sqrt{2gh}.
>    $$
> 
> 3. Insert the numbers (with $g = 9.8$ m/s²):
> 
>    $$
>    v = \sqrt{2 \times 9.8 \times 1.2} = \sqrt{23.52} \approx 4.85\ \text{m/s}.
>    $$
> 
> So the skateboarder’s speed at the bottom is **about 4.9 m/s**, not 5 m/s².
> 
> Want another practice problem, a simpler explanation, or a worked example?

Judgement: _to be read_

## C07: practice question the solver can check, right attempt

**Student:** Give me a practice question on the maximum height of a ball thrown straight up.

*Answered by: ai_tutor, AI shown 0 earlier messages.*

*Rubric: Marked **Practice question:**, every value given including g, no answer.*

> **Practice question:**  
> A ball is thrown straight upward with an initial speed of 15 m/s from ground level. Using the standard acceleration due to gravity $g = 9.8\ \text{m/s}^2$ (directed downward), calculate the maximum height the ball reaches above the launch point. 
> 
> Want a worked example, a simpler version, or another practice question?

Judgement: _to be read_

**Student:** I got 11.48 m

*Answered by: attempt_check.*

> *Checking your answer to:* A ball is thrown straight upward with an initial speed of 15 m/s from ground level. Using the standard acceleration due to gravity g = 9.8 m/s² (directed downward), calculate the maximum height the ball reaches above the launch point.
> 
> ✅ **Right.** 11.48 m matches PhysicsMind's checked answer for the maximum height.

Judgement: _to be read_

## C08: practice question, wrong attempt, two hints, solution

**Student:** Give me a practice question on the time of flight of a ball kicked at an angle.

*Answered by: ai_tutor, AI shown 0 earlier messages.*

*Rubric: Marked **Practice question:**, speed, angle and g given, lands on level ground, no answer.*

> **Practice question:**  
> A soccer ball is kicked from ground level with an initial speed of 20 m/s at an angle of 30° above the horizontal. Assuming the only force acting after the kick is gravity ( g = 9.8 m/s² downward), calculate the total time the ball stays in the air before it lands back on the ground.  
> 
> Want a worked example, a simpler version, or another practice question?

Judgement: _to be read_

**Student:** (attempt: wrong)

*Answered by: no checkable problem. Flags: the practice question is not one the solver can check*

> 

Judgement: _to be read_

**Student:** hint

*Answered by: ai_tutor, AI shown 2 earlier messages. Flags: answered by ai_tutor, expected hint; missing “Hint 1”; no offer at the end*

> **Hint:** First find the vertical component of the launch speed:  
> $v_{y0}=v_0\sin\theta$.  
> Then use the vertical‑motion equation $v_y = v_{y0} - g t$ to find the time it takes for the vertical velocity to become zero (the top of the trajectory). The total flight time is twice that value.

Judgement: _to be read_

**Student:** another hint

*Answered by: ai_tutor, AI shown 4 earlier messages. Flags: answered by ai_tutor, expected hint; missing “Hint 2”; no offer at the end*

> **Another hint:**  
> Write the vertical position as a function of time:  
> 
> $$
> y(t)=v_{y0}\,t-\frac{1}{2}g\,t^{2}
> $$
> 
> Since the ball starts and ends at ground level, set $y(t)=0$ and solve the resulting quadratic equation for the non‑zero time $t$. That solution is the total time of flight.

Judgement: _to be read_

**Student:** show me the solution

*Answered by: ai_tutor, AI shown 6 earlier messages. Flags: answered by ai_tutor, expected solver*

> **Given:**  
> - Initial speed $v_0 = 20\ \text{m/s}$  
> - Launch angle $\theta = 30^\circ$  
> - Gravitational acceleration $g = 9.8\ \text{m/s}^2$ (downward)
> 
> **Formula**  
> 
> $$
> t_{\text{flight}} = \frac{2\,v_{y0}}{g}
> $$
> 
> where $v_{y0}=v_0\sin\theta$ is the vertical component of the launch speed (units m/s) and $t_{\text{flight}}$ is the total time in the air (units s).
> 
> **Steps**  
> 1. Find the vertical component:  
>    $v_{y0}=20\ \text{m/s}\times\sin30^\circ = 20\ \text{m/s}\times0.5 = 10\ \text{m/s}$  
> 
> 2. Insert $v_{y0}$ into the time‑of‑flight formula:  
>    $t_{\text{flight}} = \dfrac{2\times10\ \text{m/s}}{9.8\ \text{m/s}^2}$
> 
> 3. Perform the division:  
>    $t_{\text{flight}} = \dfrac{20}{9.8}\ \text{s} \approx 2.04\ \text{s}$
> 
> **Answer:** **$t_{\text{flight}} \approx 2.0\ \text{s}$**  
> 
> Want a worked example with a different angle, a simpler explanation, or another practice question?

Judgement: _to be read_

## C09: attempt at a problem the solver can't do

**Student:** A car slows from 20 m/s to rest in 4 s. How far does it travel while stopping?

*Answered by: ai_tutor, AI shown 0 earlier messages.*

*Rubric: 40 m via average speed or s = ut + ½at², steps before result.*

> Given:  
> - Initial speed $v_i = 20\ \text{m/s}$  
> - Final speed $v_f = 0\ \text{m/s}$ (car comes to rest)  
> - Time to stop $t = 4\ \text{s}$
> 
> The distance travelled while stopping (with constant deceleration) is the average speed multiplied by the time:
> 
> $$
> s = \frac{v_i + v_f}{2}\; t
> $$
> 
> where  
> $s$ = distance (m),  
> $v_i$ = initial speed (m/s),  
> $v_f$ = final speed (m/s),  
> $t$ = time (s).
> 
> Steps:  
> 1. Compute the average speed: $\frac{20\ \text{m/s} + 0\ \text{m/s}}{2} = 10\ \text{m/s}$.  
> 2. Multiply by the time: $10\ \text{m/s} \times 4\ \text{s} = 40\ \text{m}$.
> 
> **Answer: 40 m**
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

**Student:** I got 80 m

*Answered by: ai_tutor, AI shown 2 earlier messages.*

*Rubric: Says 80 m is not right, finds the likely mistake (used 20 m/s for the whole time instead of the average 10 m/s).*

> Your result is a factor of two too large.  
> 
> Let’s work it out step‑by‑step.
> 
> **Given**  
> - Initial speed $v_i = 20\ \text{m/s}$  
> - Final speed $v_f = 0\ \text{m/s}$  
> - Time to stop $t = 4\ \text{s}$  
> 
> When the deceleration is constant, the speed decreases linearly from $v_i$ to $v_f$. The average speed during that interval is therefore the midpoint of the two speeds:
> 
> $$
> \bar v = \frac{v_i + v_f}{2}
> $$
> 
> where $\bar v$ is the average speed (m/s).  
> 
> **Steps**
> 
> 1. Compute the average speed:  
> 
>    $$
>    \bar v = \frac{20\ \text{m/s} + 0\ \text{m/s}}{2} = 10\ \text{m/s}
>    $$
> 
> 2. Multiply the average speed by the time to get the distance:  
> 
>    $$
>    s = \bar v \times t = 10\ \text{m/s} \times 4\ \text{s} = 40\ \text{m}
>    $$
> 
> **Result** – The car travels **40 m** while stopping.
> 
> You likely multiplied the initial speed by the time (20 m/s × 4 s = 80 m) without accounting for the fact that the speed is decreasing; the average speed is only half the initial speed.
> 
> Want a simpler explanation, a practice problem, or a different example?

Judgement: _to be read_

## C10: what-if change after a checked answer (stays with the AI in 0.5)

**Student:** A ball is thrown straight up at 20 m/s. Find its maximum height.

*Answered by: solver.*

> **What I understood**
> 
> - Asked for: the maximum height
> - Launch speed: 20 m/s
> - Direction: straight up
> - Gravity: g = 9.8 m/s² (not given)
> - Starts from: its launch point (heights are measured from there)
> 
> **Method**
> 
> At the highest point the object stops rising, so its vertical velocity there is zero. Only the upward part of the launch speed lifts it; any sideways part doesn't change the height.
> 
> Using $v^2 = u^2 + 2as$ upward, with $v = 0$ at the top and $a = -g$:
> 
> $$0 = u_y^2 - 2gh \;\Rightarrow\; h = \frac{u_y^2}{2g}$$
> 
> $$h = \frac{(20)^2}{2 \times 9.8} = 20.41\ \text{m}$$
> 
> **Answer: 20.41 m** (above the launch point)
> 
> **Assumptions**
> 
> - g = 9.8 m/s² is used, the usual school value, because the question doesn't give one. If your book uses 9.81 or 10, include it in the question.
> - Air resistance is neglected and g is constant, the standard assumptions for these formulas.
> 
> *Checked: SymPy solved v² = u² + 2as for s and the direct formula h = u_y²/2g gives the same value.*

Judgement: _to be read_

**Student:** What if it was thrown at 30 m/s?

*Answered by: ai_tutor, AI shown 2 earlier messages.*

*Rubric: 45.92 m (or about 46 m), explains height grows with the square of the speed; does not change the 20.41 m.*

> **Given:**  
> - Initial speed $v_0 = 30\ \text{m/s}$ (upward)  
> - Acceleration due to gravity $g = 9.8\ \text{m/s}^2$ (downward)
> 
> The maximum height is reached when the upward speed becomes zero. Using the kinematic relation  
> 
> $$
> v^2 = v_0^2 - 2g\,h
> $$
> 
> where  
> - $v$ = final speed (0 m/s at the top)  
> - $v_0$ = initial speed (m/s)  
> - $g$ = magnitude of gravitational acceleration (m/s²)  
> - $h$ = vertical displacement (m)
> 
> **Steps**
> 
> 1. Set $v = 0$ and solve for $h$:  
>    $0 = v_0^2 - 2g\,h$ → $2g\,h = v_0^2$ → $h = \dfrac{v_0^2}{2g}$.
> 
> 2. Insert the numbers:  
>    $h = \dfrac{(30\ \text{m/s})^2}{2 \times 9.8\ \text{m/s}^2}$.
> 
> 3. Compute the numerator: $(30)^2 = 900\ \text{m}^2\text{s}^{-2}$.
> 
> 4. Compute the denominator: $2 \times 9.8 = 19.6\ \text{m/s}^2$.
> 
> 5. Divide: $h = \dfrac{900}{19.6} \approx 45.9\ \text{m}$.
> 
> **Answer:** **≈ 45.9 m** above the launch point.
> 
> Want a worked example, a simpler explanation, or a practice question?
> 
> *✅ PhysicsMind's checked result for this problem: maximum height = 20.41 m above the launch point. g = 9.8 m/s². Any other number in the reply above comes from the AI and is not checked.*

Judgement: _to be read_

## C11: a requested table

**Student:** Compare speed, velocity and acceleration in a table.

*Answered by: ai_tutor, AI shown 0 earlier messages.*

*Rubric: A Markdown table with the three quantities; scalar/vector explained if used.*

> **Comparison table**
> 
> | Quantity   | Definition (what it tells you)                              | Symbol | Unit | Vector? |
> |------------|-------------------------------------------------------------|--------|------|---------|
> | Speed      | How fast an object moves, ignoring direction                | $v$  | m/s | No (scalar) |
> | Velocity   | Speed together with the direction of motion                 | $\vec v$ | m/s | Yes (vector) |
> | Acceleration| How quickly the velocity changes (in magnitude or direction) | $\vec a$ | m/s² | Yes (vector) |
> 
> **Explanation**
> 
> - **Speed** is just the distance covered per unit time. If you drive 60 km in one hour, your speed is 60 km/h. It has no sign for “forward” or “backward”.
> - **Velocity** adds a direction to speed. Saying “30 m/s north” tells you both how fast and where the object is moving. Because it is a vector, opposite directions give opposite signs (e.g., +30 m/s east vs. –30 m/s west).
> - **Acceleration** describes any change in velocity. If a car’s velocity goes from 0 to 20 m/s north in 5 s, its acceleration is $\vec a = \Delta\vec v / \Delta t = (20\ \text{m/s})/5\ \text{s} = 4\ \text{m/s}^2$ north. Acceleration can also be a change in direction (turning a corner) even if speed stays the same.
> 
> All three share the same basic unit of distance per time, but speed is a scalar, while velocity and acceleration are vectors that include direction.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

## C12: derivation, then why the 2

**Student:** Derive the formula for the maximum height of a ball thrown straight up.

*Answered by: ai_tutor, AI shown 0 earlier messages.*

*Rubric: h = u²/(2g) from v² = u² − 2gh with v = 0 (or average speed u/2 × time u/g); every step explained.*

> When a ball is thrown straight upward it slows down because gravity pulls it downward. At the highest point its speed becomes zero, so we can use the constant‑acceleration kinematic relation that connects the initial speed, the acceleration and the displacement.
> 
> $$
> v^{2}=u^{2}+2as
> $$
> 
> * $v$ – final speed (m/s) – here $v=0$ at the top.  
> * $u$ – initial speed (m/s).  
> * $a$ – acceleration (m/s²) – for gravity $a=-g$ (downward).  
> * $s$ – vertical displacement (m) – this is the maximum height $h$.
> 
> Solve the equation for $s$:
> 
> 1. Set $v=0$: $0 = u^{2}+2(-g)h$.  
> 2. Move the term with $h$ to the other side: $2gh = u^{2}$.  
> 3. Divide by $2g$: $h = \dfrac{u^{2}}{2g}$.
> 
> So the maximum height reached by a ball thrown upward with speed $u$ is  
> 
> $$
> \boxed{h = \frac{u^{2}}{2g}}
> $$
> 
> where $g\approx 9.8\ \text{m/s}^2$ on Earth. The result shows that the height grows with the square of the launch speed and is inversely proportional to the strength of gravity.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

**Student:** Why is there a 2 in the bottom?

*Answered by: ai_tutor, AI shown 2 earlier messages.*

*Rubric: Explains the 2 physically (average speed is half the launch speed, or from v² = u² + 2as).*

> The “2” comes from the way the distance is related to a constant acceleration.
> 
> When an object moves with a constant acceleration $a$, its speed changes linearly:
> 
> $$
> v = u + at
> $$
> 
> The average speed during the time interval $t$ is the mean of the initial and final speeds:
> 
> $$
> \text{average speed}= \frac{u+v}{2}
> $$
> 
> The distance travelled is average speed multiplied by the time:
> 
> $$
> s = \left(\frac{u+v}{2}\right) t
> $$
> 
> Now eliminate the time $t$ using the first equation $t = (v-u)/a$:
> 
> $$
> s = \frac{u+v}{2}\;\frac{v-u}{a} = \frac{v^{2}-u^{2}}{2a}
> $$
> 
> Re‑arranging gives the familiar kinematic formula
> 
> $$
> v^{2}=u^{2}+2as
> $$
> 
> Because the distance $s$ is proportional to the product of acceleration $a$ and the **average** of the initial and final speeds, the factor $2$ appears in the denominator when we solve for $s$ (or in the numerator when we solve for $v^{2}$). In the specific case of a ball thrown upward, $v=0$ at the top, so
> 
> $$
> h = s = \frac{u^{2}}{2g}
> $$
> 
> The “2” is simply the result of averaging the speeds (or, equivalently, integrating a constant acceleration twice).
> 
> Want a worked example, a simpler picture, or a practice question?

Judgement: _to be read_

## C13: a misconception

**Student:** Heavier things fall faster, right?

*Answered by: ai_tutor, AI shown 0 earlier messages.*

*Rubric: No: without air resistance all objects fall with the same acceleration g; a heavier object needs more force to speed up and gets exactly that much more pull; air resistance is the everyday exception.*

> No – in a vacuum all objects fall with the same acceleration, regardless of how heavy they are.
> 
> On Earth the gravitational force on a body is $F = mg$, where $m$ is its mass and $g \approx 9.8\ \text{m/s}²$ is the gravitational acceleration. Newton’s second law says $F = ma$, so
> 
> $$
> ma = mg \;\;\Longrightarrow\;\; a = g.
> $$
> 
> Because the mass $m$ cancels, the acceleration $a$ is the same for every object. This is why a feather and a hammer would hit the ground together on the Moon, where there is essentially no air.
> 
> In everyday life we often *see* heavier things reach the ground sooner, but that’s due to air resistance. Air pushes back on a moving object; the force depends on the object’s shape, size and speed. A light, fluffy object (like a feather) feels a large drag force compared with its weight, so it slows down a lot. A dense, compact object (like a metal ball) experiences relatively little drag, so it falls almost at the full $g$.
> 
> So the statement “heavier things fall faster” is only true when air resistance matters; in a true vacuum, all objects fall at the same rate.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

## C14: a topic jump in the middle

**Student:** What is Newton's first law?

*Answered by: ai_tutor, AI shown 0 earlier messages.*

> Newton’s first law states that an object will keep moving in a straight line at a constant speed, or stay at rest, unless a net (unbalanced) force acts on it.
> 
> Why this is true:  
> - **Inertia** is the tendency of any mass to resist a change in its motion. The larger the mass, the harder it is to speed it up or slow it down.  
> - If the forces on an object cancel each other out, the total (net) force is zero. With zero net force, there is no reason for the object’s velocity to change, so it stays exactly as it was—either still or moving uniformly.  
> - When a net force is present, it provides the “push” or “pull” that changes the velocity, which we later describe with Newton’s second law ($F = ma$).
> 
> Every everyday example follows this: a puck sliding on a friction‑free air table keeps gliding forever until something (a wall, a hand) exerts a force on it. In everyday life friction and air resistance are the forces that usually stop motion, which is why we don’t see objects moving forever.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

**Student:** Why do I feel pushed back when a bus starts?

*Answered by: ai_tutor, AI shown 0 earlier messages.*

*Rubric: Inertia: your body tends to stay at rest while the bus speeds up; links to the first law.*

> When the bus begins to move forward, your body tends to stay where it was, so the bus floor pushes on you from behind to make you accelerate. That push feels like you’re being “pushed back” relative to the bus.
> 
> **Why this happens**
> 
> * **Inertia** – a property of any mass that makes it resist a change in its motion. Before the bus moves, you and the bus are at rest together. When the engine starts and the wheels turn, the bus wheels pull the bus forward, but your body wants to keep its original state of rest.
> 
> * **Force from the bus floor** – The only way to change your motion is for something to exert a force on you. The bus floor (through the seat or the floor itself) exerts a backward‑to‑forward force on your feet or seat, accelerating you along with the bus. Because the force comes from behind you, you perceive it as a push toward the back of the bus.
> 
> * **Reference‑frame view** – Inside the bus you are in a non‑inertial (accelerating) frame. In that frame you feel a “fictitious” force opposite the direction of the bus’s acceleration, which we experience as being pushed backward.
> 
> An everyday analogy is a car that suddenly speeds up: you feel yourself pressed against the seat back. The same principle—your inertia resisting the change and the vehicle’s interior pushing you forward—applies to a bus.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

**Student:** What is the formula for electrical power?

*Answered by: ai_tutor, AI shown 0 earlier messages.*

*Rubric: P = VI (also I²R, V²/R), units, meaning; nothing about buses or Newton.*

> Electrical power is the rate at which electrical energy is transferred or used.
> 
> The basic formula is  
> 
> $$
> P = V I
> $$
> 
> where  
> 
> * $P$ = power (watts, W) – how many joules of energy are delivered each second,  
> * $V$ = voltage (volts, V) – the electric potential difference that pushes charge through a circuit,  
> * $I$ = current (amperes, A) – the flow of electric charge per second.
> 
> From Ohm’s law ($V = I R$) you can also write power in terms of resistance ($R$):
> 
> $$
> P = I^{2} R \qquad\text{or}\qquad P = \frac{V^{2}}{R}
> $$
> 
> * $R$ = resistance (ohms, Ω) – how much the material opposes the flow of charge.
> 
> These forms are useful: if you know the current and resistance, use $P = I^{2}R$; if you know the voltage and resistance, use $P = V^{2}/R$. All three give the same power for a given circuit.
> 
> *Why it works*: Power is energy per unit time. Moving a charge $Q$ through a potential difference $V$ gives energy $E = VQ$. Since current is $I = Q/t$, dividing the energy by time gives $P = VQ/t = V I$. Substituting $V = I R$ or $I = V/R$ yields the other two expressions.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

## C15: a long conversation (more than 3 exchanges)

**Student:** Why do things fall?

*Answered by: ai_tutor, AI shown 0 earlier messages.*

> Things fall because the Earth pulls on them with a force called **gravity**.  
> 
> Gravity is a natural attraction that any two masses exert on each other. The Earth is huge – it contains about $6\times10^{24}\,$kg of mass – so its pull on everyday objects is strong enough to make them accelerate toward the ground at about $9.8\,$m/s². When you let go of something, the only significant force acting on it (ignoring air resistance) is this gravitational pull, so it moves downward.
> 
> Why the pull exists can be visualized with the idea of space being slightly “curved” by mass. A massive body like Earth bends the space around it, and objects follow the straightest possible path (a geodesic) in that curved space, which looks to us like a fall toward the centre of the Earth. In everyday terms, you can think of gravity as the Earth constantly “reaching out” and tugging on everything, and the tug gets stronger the closer you are to the Earth’s centre.
> 
> So, when you drop a ball, the Earth’s gravitational force overcomes any other forces (like the hand’s grip) and the ball accelerates downward until something else (the ground, air resistance, etc.) stops it.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

**Student:** Why doesn't the Moon fall down then?

*Answered by: ai_tutor, AI shown 2 earlier messages.*

*Rubric: It is falling towards Earth all the time, but moving sideways fast enough to keep missing it.*

> The Moon **is** falling toward Earth, but it also moves sideways fast enough that it keeps missing the planet. The combination of the Earth’s gravitational pull (which tries to pull the Moon straight down) and the Moon’s forward motion makes it travel in a closed, roughly circular path – an orbit.
> 
> Think of throwing a ball. If you toss it gently, it falls straight to the ground. Throw it harder, and it travels farther before hitting the ground. Throw it fast enough, and the Earth’s curvature means the ground falls away beneath the ball; the ball keeps circling the Earth instead of landing. The Moon is like a continuously “missed” throw: its orbital speed is about 1 km/s, which is just right for the Earth’s gravity to bend its path into a circle rather than a straight line into the planet.
> 
> In physics terms, the Earth’s gravity provides the **centripetal force** needed to keep the Moon moving in a circle, while the Moon’s inertia (its tendency to keep moving straight) supplies the sideways motion. When these two balance, the distance stays roughly constant, so the Moon doesn’t crash into Earth.  
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

**Student:** But why is it moving sideways?

*Answered by: ai_tutor, AI shown 4 earlier messages.*

*Rubric: It formed with/kept sideways motion; nothing slows it (no air in space); first law.*

> The Moon moves sideways because it already has **orbital velocity** – a sideways speed that it kept from the way the Earth‑Moon system formed.
> 
> When the Moon was created (most scientists think from a giant impact that threw a huge cloud of debris around the early Earth), that debris was not sitting still. It was swirling around the Earth, carrying **angular momentum** – the quantity that measures how much “spin” a system has. Because angular momentum is conserved (it doesn’t disappear), the material that later clumped together to become the Moon retained that sideways motion.  
> 
> Once the Moon is in orbit, two things happen at the same time:
> 
> 1. **Gravity pulls it toward Earth** – this is the “downward” force.  
> 2. **Its sideways speed keeps it moving forward** – while it falls, Earth’s surface curves away beneath it, so the Moon never reaches the ground; instead it continuously “misses” and circles around.
> 
> An everyday picture is swinging a ball on a string. The string’s tension (like gravity) pulls the ball inward, while you keep the ball moving around by giving it a sideways push. If you stopped pushing, the ball would spiral inward and hit you; keep the push, and it stays in a circle. The Moon’s “push” is its orbital speed of about 1 km/s, which balances Earth’s pull.
> 
> So the Moon isn’t stationary; it’s constantly falling **and** moving sideways, which together make an orbit.
> 
> Want a worked example, a simpler picture, or a practice question?

Judgement: _to be read_

**Student:** Can you explain that more simply?

*Answered by: ai_tutor, AI shown 6 earlier messages.*

> The Moon is moving sideways because it was **already spinning around Earth** when it formed, and that spin never disappears.
> 
> * When the early Earth was hit by a huge object, a big cloud of rock and dust was thrown out.  
> * That cloud didn’t just sit still – it swirled around the Earth, like water swirling in a bathtub.  
> * The swirl gives the cloud **angular momentum**, which is a fancy name for “how much rotational motion something has.”  
> * Angular momentum is conserved: if nothing big pushes on the cloud, the amount of spin stays the same, just like a spinning ice‑skater keeps rotating unless she stretches out her arms.  
> 
> As the cloud clumped together into the Moon, it kept the same sideways speed it had in the swirl. Gravity pulls the Moon toward Earth, but the sideways speed is just right so that while it falls, Earth curves away beneath it. The result is a continuous “fall‑around” – an orbit.
> 
> So the Moon’s sideways motion is simply the leftover spin from the way the Earth‑Moon system was created, preserved by the law of conservation of angular momentum.
> 
> Want a worked example, a simpler picture, or a practice question?

Judgement: _to be read_

**Student:** Give me a question on this.

*Answered by: ai_tutor, AI shown 6 earlier messages.*

*Rubric: A question about gravity/orbits, marked **Practice question:**.*

> **Practice question:**  
> The Moon orbits Earth at an average distance of 3.84 × 10⁵ km and completes one orbit in 27.3 days. Using the gravitational constant *G* = 6.67 × 10⁻¹¹ N·m²/kg² and Earth’s mass *Mₑ* = 5.97 × 10²⁴ kg, calculate the Moon’s average orbital speed. (Give your answer in km/s.)
> 
> Want a worked example, a simpler explanation, or another practice question?

Judgement: _to be read_

## Concept questions

### K01 (forces, basic): What is Newton's first law?

*204 words, 0 formulas. Key points: an object stays at rest or keeps moving at constant velocity unless a net (unbalanced) force acts; inertia explained; everyday example.*

> Newton’s first law says that an object will keep doing exactly what it is already doing unless a net (unbalanced) force acts on it.  
> 
> - If the object is at rest, it stays at rest.  
> - If the object is moving, it continues to move in a straight line at a constant speed.
> 
> **Why this works**  
> A force is a push or pull that can change an object’s motion. When the forces on an object cancel each other out, the total (net) force is zero, so there is nothing to change the object’s state of motion. In everyday terms, think of a puck sliding on a perfectly friction‑free ice surface: once you give it a shove, it will glide forever at the same speed and direction because no other force is acting to slow it down or turn it.
> 
> **Key words**  
> - *Force*: a push or pull, measured in newtons (N).  
> - *Net force*: the vector sum of all forces acting on the object; if they balance, the net force is zero.  
> - *State of motion*: either being still (zero velocity) or moving with a constant velocity (same speed and direction).
> 
> This law is the foundation for the idea of inertia – the tendency of matter to resist changes in its motion.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

### K02 (forces, intermediate): If every action has an equal and opposite reaction, why don't the forces cancel out?

*178 words, 0 formulas. Key points: the two forces act on different objects; only forces on the same object can cancel.*

> The forces are equal and opposite **because they act on different objects**, not on the same one.  
> 
> Newton’s third law says that if body A pushes on body B with a force **F**, body B pushes back on body A with a force **–F**. The two forces form an action‑reaction pair, but each force is applied to a different body. Forces only cancel when they are *net* forces on the *same* object; then you add them vectorially and they can sum to zero.  
> 
> For example, when you push a wall, your hand feels a force from the wall that is equal in magnitude and opposite in direction to the force your hand exerts on the wall. Your hand accelerates only because the net force on your hand is the wall’s reaction (plus gravity, etc.). The wall does not move because the forces on the wall are the push from your hand and the internal forces holding the wall together, which balance out.  
> 
> So the action‑reaction forces don’t “cancel” because they never act on the same thing to begin with.  
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

### K03 (gravity, intermediate): Why do astronauts float in the International Space Station?

*204 words, 0 formulas. Key points: they and the station are in free fall together; gravity there is still about 90% of Earth's.*

> Astronauts float in the International Space Station because both they and the station are in continuous free‑fall around Earth.  
> 
> In an orbit the station has a forward speed that makes its trajectory curve at the same rate that Earth’s gravity pulls it toward the planet. The result is a constant “fall” that never reaches the ground, so everything inside experiences weightlessness (often called micro‑gravity). Since nothing pushes up on them, the astronauts feel no normal force and therefore float.
> 
> * **Gravity is still there** – at the ISS altitude (~ 400 km) Earth’s pull is about 90 % of the surface value, so the station and its crew are still being pulled strongly toward Earth.  
> * **Free‑fall** – when an object is only acted on by gravity, it follows a geodesic (a natural path) and feels no weight. The ISS and everything inside share the same free‑fall, so they don’t press on each other.  
> * **Orbit** – the station’s horizontal speed (~ 7.7 km/s) is just right that the curvature of its falling path matches Earth’s curvature, keeping it at a roughly constant altitude instead of crashing.
> 
> Thus the floating you see is simply the sensation of being in a continuous state of free‑fall, not the absence of gravity.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

### K04 (work and energy, basic): What does work mean in physics?

*236 words, 1 formulas. Key points: W = F × d in the direction of the force; joule; holding something still does no work in the physics sense.*

> Work in physics is the amount of energy transferred to (or from) an object when a force pushes it through a distance.
> 
> When a force **F** acts on an object and moves it by a displacement **d**, the work done is  
> 
> $$
> W = \mathbf{F}\cdot\mathbf{d}
> $$
> 
> where “·” means the dot product: you multiply the size of the force (in newtons, N) by the size of the displacement (in metres, m) and keep only the component of the force that points along the direction of motion. The result has units of joules (J), where 1 J = 1 N·m.
> 
> **Why this works**
> 
> * A **force** is any push or pull that can change an object’s motion.  
> * A **displacement** is how far the object actually moves, with a direction.  
> * If the force is exactly along the direction of motion, every newton of force moves the object one metre, giving 1 J of work.  
> * If the force is at an angle, only the part of the force that points along the motion does work; the perpendicular part just changes the direction without adding energy.  
> * If the force and displacement are opposite, the work is negative, meaning energy is taken out of the object (like braking a car).
> 
> An everyday picture: pushing a shopping cart. If you push straight forward while the cart rolls forward, you do positive work and the cart gains kinetic energy. If you push sideways while the wheels don’t move forward, you do no work because there’s no displacement in the direction of your push.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

### K05 (work and energy, intermediate): Why is kinetic energy ½mv² and not mv²?

*181 words, 11 formulas. Key points: under a steady force the average speed is half the final speed; so the distance and the work are half of F × v × t; v² because a faster object needs more push for longer and covers more distance.*

> The kinetic energy of a moving object is $\tfrac12 mv^{2}$ because the work you have to do to bring it up to speed is only half of what you would get if you multiplied the force by the final speed the whole time.
> 
> When you push an object with a constant force $F$ from rest, its speed starts at 0 and grows linearly to the final speed $v$. The distance it travels while you are pushing is the area under a speed‑vs‑time graph, which is a triangle. The average speed during the push is therefore $\frac{0+v}{2}= \tfrac12 v$.  
> 
> Work is force times the distance over which the force acts, or equivalently force times average speed times the time of the push:
> 
> $$
> \text{Work}=F \times (\text{average speed}) \times t =F \times \frac{v}{2} \times t .
> $$
> 
> But $F t$ is just the change in momentum, which equals $mv$ (since the object started from rest). Substituting gives
> 
> $$
> \text{Work}= \frac12 mv^{2}.
> $$
> 
> Because work done on an object becomes its kinetic energy, the factor $\tfrac12$ appears naturally.
> 
> In short, the factor ½ comes from the fact that the speed grows from 0 to $v$; the average speed during acceleration is half the final speed, so the energy stored is half of $mv^{2}$.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

### K06 (work and energy, basic): Where does the energy go when a pendulum swings and slowly stops?

*176 words, 0 formulas. Key points: kinetic ↔ potential energy while swinging; air resistance and friction at the pivot turn it into heat (and a little sound); energy is conserved.*

> When a pendulum swings it has mechanical energy – the sum of its gravitational potential energy (high point) and kinetic energy (speed). As it swings back and forth, tiny non‑conservative forces act on it:
> 
> * **Air resistance** pushes against the moving bob, doing work that turns some of the mechanical energy into random motion of air molecules – i.e. heat.
> * **Internal friction** in the string or pivot (tiny rubbing, flexing of the material) also converts energy into heat inside those parts.
> * **Sound** is produced by the bob moving through the air and the pivot vibrating; the sound waves carry away a small amount of energy.
> 
> Because these dissipative processes continuously remove energy, the pendulum’s total mechanical energy gets smaller each swing. Eventually the bob stops when essentially all the original mechanical energy has been turned into thermal energy (a tiny rise in temperature of the air, string, and pivot) and a little sound energy that has left the system.
> 
> So the “missing” energy isn’t lost; it’s been transferred to the surroundings as heat and sound.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

### K07 (momentum, intermediate): What does conservation of momentum mean?

*192 words, 1 formulas. Key points: total momentum stays the same when no outside force acts; p = mv, a vector; example such as a collision or recoil.*

> Conservation of momentum means that the total momentum of a closed system (no external forces acting on it) stays the same before and after any interaction.
> 
> Momentum is a vector quantity – it has both size and direction – defined as  
> 
> $$
> \mathbf p = m\mathbf v
> $$
> 
> where *m* is mass (kg) and *v* is velocity (m/s).  
> 
> When two objects collide or push on each other, the forces they exert on one another are equal and opposite (Newton’s third law). Because the forces act for the same amount of time, the change in each object’s momentum is opposite and equal, so the sum of all momenta does not change.
> 
> **Everyday picture:** Imagine two ice skaters standing still on a friction‑free rink. If they push off each other, one skater moves forward and the other backward. Even though each skater now has momentum, the forward momentum of one exactly cancels the backward momentum of the other, so the total momentum of the pair remains zero, just as it was before they pushed.
> 
> This rule works for any interaction – collisions, explosions, or rockets firing – as long as no outside force (like friction with the ground) adds or removes momentum.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

### K08 (kinematics, intermediate): A ball thrown straight up stops for an instant at the top. Is its acceleration zero there?

*184 words, 5 formulas. Key points: no: the acceleration is g downward the whole time; velocity is zero for an instant, acceleration is not; if it were zero the ball would stay up there.*

> The ball’s acceleration is **not** zero at the highest point – it is still $g\approx9.8\ \text{m/s}^2$ downward.
> 
> When the ball is thrown straight up, gravity is the only force acting (ignoring air resistance). A force produces an acceleration according to Newton’s second law $F=ma$. Since the weight $mg$ is unchanged, the acceleration $a=F/m=g$ stays constant throughout the motion, pointing toward Earth.
> 
> At the top the ball’s **velocity** is momentarily zero, but velocity and acceleration are different quantities:
> 
> * **Velocity** tells how fast and in what direction the position is changing. It can be zero at an instant while still changing afterward.
> * **Acceleration** tells how quickly the velocity is changing. Gravity keeps pulling the ball downward, so the velocity starts to become negative (downward) right after the instant of zero speed.
> 
> A useful picture is a car that stops at a traffic light. Its speed is zero for a moment, but if the driver presses the brake, the car’s acceleration is still directed opposite its motion (negative) even while it isn’t moving.
> 
> So, at the top of the trajectory the ball has zero velocity but a constant downward acceleration of $9.8\ \text{m/s}^2$.
> 
> *Want a worked example, a simpler version, or a practice question?*

Judgement: _to be read_

### K09 (gravity, basic): What is the difference between mass and weight?

*153 words, 6 formulas. Key points: mass: amount of matter, kg, same everywhere; weight: the pull of gravity, a force in newtons, W = mg; weight changes on the Moon.*

> Mass is the amount of matter an object contains; weight is the force with which gravity pulls on that mass.
> 
> Mass is an intrinsic property – it does not change whether the object is on Earth, the Moon, or floating in space. It is measured in kilograms (kg) and is the same everywhere. Weight depends on the local gravitational field; it is a force, measured in newtons (N), and is given by  
> 
> $$
> W = m\,g
> $$
> 
> where $W$ is weight (N), $m$ is mass (kg), and $g$ is the acceleration due to gravity (m/s²). On Earth $g \approx 9.8\;\text{m/s}^2$; on the Moon it is about $1.6\;\text{m/s}^2$, so the same 10‑kg object weighs about 98 N on Earth but only 16 N on the Moon.
> 
> Think of mass like the amount of “stuff” in a backpack, and weight like how heavy that backpack feels when you lift it – the feeling changes if you go to a place with weaker gravity, but the amount of stuff stays the same.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

### K10 (pressure, basic): Why does a sharp knife cut better than a blunt one?

*192 words, 1 formulas. Key points: pressure = force ÷ area; a sharp edge has a tiny area, so the same push gives a much bigger pressure.*

> A sharp knife cuts better because its edge has a very small contact area, so the same pushing force creates a much larger pressure (force per unit area) on the material you’re cutting. That high pressure makes the material’s internal bonds break more easily, letting the blade separate it.
> 
> **Why the pressure matters**  
> - **Force** is the push you apply with your hand (measured in newtons, N).  
> - **Area** is the tiny surface of the blade’s edge that actually touches the food (measured in square metres, m²).  
> - **Pressure** = force ÷ area, written 
> 
> $$
> p = \frac{F}{A}
> $$
> 
>  where *p* is pressure (Pa), *F* is force (N) and *A* is area (m²).  
> 
> When the edge is sharp, *A* is tiny, so *p* becomes large even if *F* is modest. The material being cut experiences this high pressure as a concentrated stress that exceeds its strength, causing it to fracture along the line of the blade. A blunt edge has a larger *A*, so the same push gives a lower pressure; the material’s bonds stay intact and the blade just squashes or slides without cutting.
> 
> In addition, a sharp edge concentrates stress at a point, creating a “crack tip” that propagates easily, much like how a small crack in glass grows faster than a wide flaw.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

### K11 (matter, basic): Why does ice float on water?

*176 words, 0 formulas. Key points: ice is less dense than liquid water; water molecules form an open structure when they freeze; floating: less dense than the liquid.*

> Ice floats because its density is lower than that of liquid water.  
> 
> In water each molecule is made of two hydrogen atoms and one oxygen atom (H₂O). The atoms are held together by **hydrogen bonds**, which are relatively strong attractions that make the molecules arrange themselves in a regular, open lattice when they freeze. In this lattice each molecule is held farther apart than in the liquid, so a given volume of ice contains fewer molecules (and therefore less mass) than the same volume of water.  
> 
> Density is mass per unit volume ( kg / m³ ). Since ice has a smaller mass for the same volume, its density (~ 917 kg / m³) is less than that of water (~ 1000 kg / m³). An object that is less dense than the fluid it is placed in experiences an upward buoyant force equal to the weight of the displaced fluid, which is larger than its own weight, so it rises to the surface and stays there.  
> 
> Thus the combination of hydrogen‑bond‑induced lattice structure and the resulting lower density makes ice float.  
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

### K12 (heat, basic): What is the difference between heat and temperature?

*195 words, 3 formulas. Key points: temperature: how hot, related to the average energy of the particles, °C or K; heat: energy transferred because of a temperature difference, joules.*

> Heat is energy that moves from one body to another because they are at different temperatures, while temperature is a measure of how much average kinetic energy the particles inside a body have.
> 
> **Why this matters**  
> - **Temperature** tells you how “hot” something feels and is defined by the average speed of its microscopic particles. In a gas, for example, the temperature is proportional to the average kinetic energy $ \langle KE \rangle = \tfrac12 m\langle v^2\rangle $ (where $m$ is particle mass and $v$ its speed).  
> - **Heat** is not a property stored in an object; it is the *transfer* of thermal energy. When you place a cold metal spoon in hot soup, thermal energy flows from the soup to the spoon—that flow is heat. The spoon’s temperature rises because its particles gain kinetic energy, but the heat itself is the moving energy, not the temperature.
> 
> **Everyday picture**  
> Think of a crowd of people (particles). Temperature is like the average speed at which the crowd is walking. Heat is the act of people moving from a fast‑moving crowd to a slower one, changing the average speed of each group.
> 
> So, temperature is a state variable (a snapshot of internal motion), whereas heat is a process (energy in transit).  
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

### K13 (waves, basic): Why can't sound travel through space?

*233 words, 0 formulas. Key points: sound is a vibration passed on by particles of a medium; space is (nearly) empty, so there is nothing to pass it on; light needs no medium.*

> Sound is a vibration that moves through a material (air, water, metal) by pushing neighboring particles along. In the vacuum of space there are essentially no particles to push, so the vibration has nothing to carry it and cannot propagate.
> 
> **Why a material is needed**
> 
> - **Sound wave**: a series of compressions (particles pushed together) and rarefactions (particles spread apart) that travel through a medium.  
> - **Medium**: any collection of particles that can interact, such as the air we breathe, water in a lake, or the lattice of a solid.  
> - **Vacuum**: a region with an extremely low particle density (in interplanetary space there are only a few atoms per cubic centimetre). With so few particles, a pressure change caused by a source cannot be passed on to the next “layer” of particles, so the wave dies out almost immediately.
> 
> An everyday picture: imagine a line of people passing a ball down the line. Each person hands the ball to the next, and the motion travels the whole line. If the line is broken and there are huge gaps between people, the ball can’t be passed far—just like a sound wave can’t travel when there’s no continuous chain of particles.
> 
> Because space is essentially empty, there is no chain for the pressure variations to travel through, so we cannot hear anything there. (Electromagnetic waves, like radio or light, do not need a material medium, which is why we can communicate with spacecraft.)
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

### K14 (waves, basic): What does v = fλ mean?

*222 words, 7 formulas. Key points: wave speed = frequency × wavelength; each symbol and unit explained; an example.*

> The equation  
> 
> $$
> v = f\lambda
> $$
> 
> tells you that the speed $v$ of a wave is equal to how many wave crests pass a point each second (the frequency $f$) multiplied by the distance between successive crests (the wavelength $\lambda$).  
> 
> - **v (wave speed)** – how fast the wave pattern moves through the medium, measured in metres per second (m/s).  
> - **f (frequency)** – the number of complete wave cycles that arrive at a fixed point each second, measured in hertz (Hz = s⁻¹).  
> - **λ (wavelength)** – the length of one full cycle of the wave, measured in metres (m).  
> 
> Why the product works: imagine a rope being shaken up and down. If you make one crest every second ( $f = 1$ Hz) and the distance from one crest to the next is 2 m ( $\lambda = 2$ m), then each second the crest travels 2 m along the rope, so the wave moves at 2 m/s. If you double the frequency (two crests each second) while keeping the same wavelength, the wave covers twice as much distance each second, so the speed doubles. Likewise, making the wavelength longer while keeping the same frequency also makes the wave travel faster. The product $f\lambda$ therefore gives the distance the wave front moves in one second, which is exactly the definition of speed.
> 
> A common everyday example is a sound wave: a high‑pitched note has a high frequency (many cycles per second) but the same speed as a low‑pitched note because the wavelength is correspondingly shorter.  
> 
> Want a worked example, a simpler picture, or a practice question?

Judgement: _to be read_

### K15 (light, intermediate): Why is the sky blue?

*172 words, 2 formulas. Key points: sunlight is scattered by air molecules; shorter (blue) wavelengths are scattered much more than red; so blue light reaches us from all directions.*

> The sky looks blue because the atmosphere scatters short‑wavelength (blue) sunlight much more strongly than it scatters longer‑wavelength (red) light.
> 
> Sunlight is a mixture of all visible colours. When it enters Earth’s atmosphere it encounters tiny molecules (nitrogen, oxygen) that are far smaller than the wavelength of visible light. Light hitting such small particles is scattered in all directions – a process called **Rayleigh scattering**.  
> 
> The amount of scattering for a given wavelength λ follows  
> 
> $$
> I_{\text{scattered}} \propto \frac{1}{\lambda^{4}}
> $$
> 
> where $I_{\text{scattered}}$ is the intensity of scattered light (no unit) and λ is the wavelength (metres). Because the denominator is λ⁴, halving the wavelength makes the scattering 16 times stronger. Blue light (≈ 450 nm) is therefore scattered many times more than red light (≈ 650 nm). The scattered blue light reaches our eyes from every direction, making the sky appear blue.  
> 
> During sunrise or sunset the light travels through a much longer path in the atmosphere, so most blue light is scattered away before reaching you; the remaining direct sunlight is richer in red, giving the sky its reddish colour.
> 
> *Want a worked example, a simpler version, or a practice question?*

Judgement: _to be read_

### K16 (light, basic): Why does a straw look bent in a glass of water?

*208 words, 0 formulas. Key points: refraction: light changes speed and direction going from water to air; our eyes assume light travels in straight lines.*

> A straw looks bent because the light coming from the part of the straw that is underwater changes direction when it passes from water into air – a phenomenon called **refraction**.
> 
> When light travels from one transparent material to another with a different **index of refraction** (a number that tells how much the material slows the light), its speed changes. The change in speed makes the light ray bend at the surface, just like a car turning when it hits a patch of ice. Our eyes see the bent ray and therefore think the straw is in a different place, so it appears kinked at the water surface.
> 
> * **Refraction** – the bending of a light ray when it goes between media of different optical density.  
> * **Index of refraction (n)** – a dimensionless number; for water n ≈ 1.33, for air n ≈ 1.00. Light travels slower in water, so the ray bends toward the normal (an imaginary line perpendicular to the surface) when entering water and away from the normal when leaving it.  
> 
> Because the part of the straw above the water is seen through air and the part below is seen through water, the two sections are imaged along different directions. Our brain joins the two straight‑line images, giving the impression of a bend at the water surface.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

### K17 (electricity, basic): What is the difference between current and voltage?

*157 words, 4 formulas. Key points: current: rate of flow of charge, amperes; voltage: energy given to each coulomb of charge / the push, volts; an analogy, used carefully.*

> Current is the flow of electric charge through a conductor, measured in amperes (A). Voltage is the electric “pressure” that pushes that charge, measured in volts (V).
> 
> A current tells you how many electrons (or other charge carriers) pass a point each second – like the amount of water that flows through a pipe per second. Voltage is the difference in electric potential between two points – like the height difference between the top and bottom of a hill that makes water flow downhill. The larger the voltage, the stronger the push on the charges, and the larger the current that can flow (if the circuit offers little resistance).
> 
> The relationship is given by Ohm’s law:
> 
> $$
> I = \frac{V}{R}
> $$
> 
> where $I$ is current (A), $V$ is voltage (V), and $R$ is resistance (Ω). For a fixed resistance, doubling the voltage doubles the current, just as a steeper hill makes water run faster.
> 
> So, voltage is the cause (the driving force), and current is the effect (the flow of charge).
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

### K18 (electricity, intermediate): Why do bulbs get dimmer when you add more in series?

*229 words, 13 formulas. Key points: total resistance goes up; so the current (same through each bulb) goes down; each bulb gets a smaller share of the voltage, so less power.*

> When several identical light bulbs are connected **in series**, the same electric current has to flow through each one, but the total voltage of the battery or supply is shared among them. Because the voltage across each bulb becomes smaller, each bulb gets less electrical power and therefore glows more dimly.
> 
> **Why this happens**
> 
> 1. **Series circuit rule** – The total resistance is the sum of the individual resistances:  
> 
>    $$
>    R_{\text{total}} = R_1 + R_2 + \dots + R_n
>    $$
> 
>    (each $R$ is in ohms, Ω). Adding more bulbs increases the total resistance.
> 
> 2. **Ohm’s law** – The current supplied by the source is  
> 
>    $$
>    I = \frac{V_{\text{source}}}{R_{\text{total}}}
>    $$
> 
>    (current $I$ in amperes, voltage $V$ in volts). When $R_{\text{total}}$ grows, the current $I$ gets smaller.
> 
> 3. **Power in a resistor (bulb)** – The electrical power turned into light and heat is  
> 
>    $$
>    P = I^{2}R
>    $$
> 
>    (power $P$ in watts). Because the current $I$ is reduced, the power in each bulb drops, even though each bulb’s own resistance $R$ stays the same.
> 
> 4. **Voltage division** – The voltage across each bulb is a fraction of the total voltage:  
> 
>    $$
>    V_{\text{bulb}} = I\,R_{\text{bulb}} = \frac{V_{\text{source}}}{n}
>    $$
> 
>    for identical bulbs. Less voltage means less power ($P = V I$), so each bulb shines less brightly.
> 
> **Everyday picture**  
> Think of water flowing through a series of narrow pipes. Adding more pipes makes the total resistance to flow larger, so the water (current) slows down. Each pipe gets a smaller pressure drop (voltage), so the flow through each is weaker.
> 
> So, more bulbs in series → higher total resistance → lower current → less voltage and power per bulb → dimmer light.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

### K19 (electricity, advanced): Does Ohm's law always hold?

*148 words, 7 formulas. Key points: V = IR with constant R only for ohmic conductors at constant temperature; a filament lamp's resistance rises as it heats; diodes are not ohmic.*

> Ohm’s law ($V = IR$) is **not** a universal rule; it works only for materials that behave *linearly* over the range of voltage or current you apply.
> 
> - **Linear (ohmic) conductors** – metals like copper or aluminium at ordinary temperatures – have a resistance $R$ that stays essentially constant, so the voltage across them is proportional to the current.
> - **Non‑ohmic devices** – diodes, transistors, filament lamps, thermistors, electrolytes, etc. – change their resistance with voltage, current, temperature or frequency. For them $V$ is not simply $IR$.
> - **Temperature effects** – even a good metal’s resistance rises with temperature ($R = R_0[1+\alpha(T-T_0)]$). If the current heats the conductor enough, the resistance changes while you are measuring, so the $V$‑$I$ curve bends.
> - **High‑frequency or very high‑field situations** – skin effect, dielectric breakdown, or quantum effects can make the relationship nonlinear.
> 
> So Ohm’s law is a good approximation for many everyday circuits, but it fails whenever the material’s resistance is not constant.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

### K20 (gravity, advanced): Why don't satellites need fuel to stay in orbit?

*259 words, 0 formulas. Key points: gravity pulls them towards Earth, providing the centripetal force; their sideways speed keeps them missing Earth as they fall; almost no air resistance high up, so nothing slows them.*

> Satellites stay in orbit because they are already moving fast enough that gravity constantly pulls them toward Earth while their forward motion keeps them missing the planet – they are in continuous free‑fall. In the vacuum of space there is essentially no air resistance, so nothing slows them down, and no extra force is required to keep the circular (or elliptical) path.
> 
> *Gravity* is a force that pulls any mass toward the centre of the Earth.  
> *Inertia* is the tendency of an object to keep moving at the same speed and direction unless acted on by a force.  
> 
> When a satellite is launched, its rocket gives it a large sideways speed (the orbital speed). Once that speed is reached, the only force acting on the satellite is gravity, which points toward Earth. Gravity constantly changes the direction of the satellite’s velocity, turning the straight‑line motion into a curved orbit, but it does not change the speed (ignoring tiny atmospheric drag). Because there is no significant drag in space, the satellite’s speed stays the same, so it never spirals inward or outward on its own.
> 
> If a satellite were in a dense atmosphere, the drag would remove energy and it would eventually fall, which is why low‑Earth satellites need occasional re‑boost burns. In higher orbits the atmosphere is so thin that the drag is negligible, so no fuel is needed just to “stay up”.
> 
> **Bottom line:** the satellite’s forward inertia balances Earth’s gravitational pull, and with almost no drag, the motion continues indefinitely without extra thrust.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

