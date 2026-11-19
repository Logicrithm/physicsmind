# PhysicsMind 0.5 conversation and concept evaluation

Run 2026-11-19. Token use (as counted by the provider): today: 46 AI answers, 59288 tokens (42279 sent, 17009 written).

**Conversations:** 15 conversations, 38 turns; right part answered 38 of 38; turns with an automatic flag: 0.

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

> At the highest point of the motion the ball stops moving **upward**.  
> Gravity is constantly pulling it downward with an acceleration of $g = 9.8\ \text{m/s}^2$. While the ball is rising, its upward velocity is being reduced by this acceleration. When the upward component has been reduced to zero, the ball can no longer go higher; that instant is the top of the trajectory.  
> 
> After that instant the same gravitational acceleration makes the velocity become negative (downward), so the ball starts to fall. The speed is not zero for the whole motion—only the **vertical component** of the velocity is zero at that instant. (If the ball were thrown at an angle, the horizontal component would still be non‑zero at the top.)
> 
> So the speed is zero at the top because gravity has exactly cancelled the initial upward motion, leaving no upward motion left for an instant before the ball begins to descend.  
> 
> Want a worked example, a simpler version, or a practice question?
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

> Momentum is a measure of how much motion an object has and how hard it is to stop or change that motion.
> 
> In physics, momentum (usually written **p**) is defined as the product of an object’s mass and its velocity:  
> 
> $$
> p = m v
> $$
> 
> * $p$ – momentum, unit kilogram‑metre per second (kg·m/s)  
> * $m$ – mass, the amount of matter in the object, unit kilogram (kg)  
> * $v$ – velocity, how fast and in what direction the object moves, unit metre per second (m/s)
> 
> Because it combines both how much stuff there is (mass) and how fast it’s moving (velocity), momentum tells us how much force is needed to bring the object to rest or to change its direction. For example, a small car moving at 20 m/s has far less momentum than a truck of the same speed, because the truck’s mass is much larger.
> 
> Momentum is a **vector**: it has both magnitude (size) and direction, just like velocity. When two objects collide, the total momentum of the system (sum of all individual momenta) stays the same if no external forces act – this is the principle of conservation of momentum.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

## C04: kinetic energy, then simpler

**Student:** What is kinetic energy and how do I calculate it?

*Answered by: ai_tutor, AI shown 0 earlier messages.*

*Rubric: KE = ½mv² with symbols and units; a physical reason for v² and the ½ a student can follow; 'work' explained if used.*

> Kinetic energy is the energy an object has because it is moving.
> 
> For a single object moving at speed $v$, its kinetic energy is  
> 
> $$
> K = \tfrac12\,m\,v^{2}
> $$
> 
> where  
> 
> * $K$ = kinetic energy (joules, J)  
> * $m$ = mass of the object (kilograms, kg)  
> * $v$ = speed of the object (metres per second, m/s)  
> 
> The factor ½ comes from the fact that when you speed an object up from rest, its average speed during the acceleration is half the final speed, so the work you do (force × distance) is only half of what it would be if the object moved at the final speed the whole time. Work is the way we transfer energy, and that transferred work becomes the object’s kinetic energy.
> 
> **Example:** A 2‑kg bowling ball rolling at 3 m/s has  
> 
> $$
> K = \tfrac12(2\;\text{kg})(3\;\text{m/s})^{2}=9\;\text{J}.
> $$
> 
> So the ball stores 9 joules of kinetic energy while it’s moving.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

**Student:** Can you explain that more simply?

*Answered by: ai_tutor, AI shown 2 earlier messages.*

*Rubric: The same idea again with fewer symbols and an everyday picture; does not ask which concept.*

> Kinetic energy is just the “energy of motion.” Anything that’s moving— a rolling ball, a flying airplane, or a sliding puck—has kinetic energy. The faster it moves or the heavier it is, the more kinetic energy it has.
> 
> Think of pushing a shopping cart. If the cart is empty (light) you need only a little push to get it moving, and it won’t keep going very fast. If the cart is full of groceries (heavy) you have to push harder, and once it’s moving it takes more effort to stop it. That extra “effort” you put in is stored as kinetic energy.
> 
> To find the amount of kinetic energy, you use the simple formula  
> 
> $$
> K = \tfrac12\,m\,v^{2}
> $$
> 
> * $K$ – kinetic energy (measured in joules, J)  
> * $m$ – mass of the object (how much matter it contains, in kilograms, kg)  
> * $v$ – speed of the object (how fast it’s moving, in metres per second, m/s)  
> 
> The “½” appears because when you speed something up from rest, its average speed during the acceleration is half the final speed, so the work you do (and thus the energy you give it) is half of what it would be if it moved at the final speed the whole time.
> 
> In short: heavier + faster = more kinetic energy; lighter + slower = less kinetic energy.  
> 
> Want a worked example, a simpler picture, or a practice question?

Judgement: _to be read_

## C05: a stated misunderstanding

**Student:** How does acceleration work?

*Answered by: ai_tutor, AI shown 0 earlier messages.*

*Rubric: Acceleration as how quickly velocity changes, a = Δv/Δt, m/s² explained, 'velocity' explained.*

> Acceleration is the rate at which an object’s speed or direction of motion changes. If you press the gas pedal in a car, the car’s speed goes up – that increase per second is its acceleration; if you turn the steering wheel, the direction changes, which is also a form of acceleration because velocity is a vector (it has both magnitude and direction).
> 
> **Why it works**
> 
> - **Velocity** is a vector that tells how fast something moves and in which direction.  
> - **Acceleration** is defined as the change in velocity divided by the time taken:  
> 
>   $$
>   \vec a = \frac{\Delta\vec v}{\Delta t}
>   $$
> 
>   where $\vec a$ is acceleration (m/s²), $\Delta\vec v$ is the change in velocity (m/s), and $\Delta t$ is the time interval (s).  
> - A net force acting on an object (like the push of the engine or friction) causes this change. Newton’s second law links them:  
> 
>   $$
>   \vec F = m\vec a
>   $$
> 
>   meaning the force $\vec F$ (N) equals the mass $m$ (kg) times the acceleration. A larger force or a lighter mass gives a larger acceleration.  
> - If the force is constant, the acceleration stays constant, and the speed grows linearly with time (e.g., a car that speeds up by 2 m/s² adds 2 m/s to its speed every second).  
> - When the direction of motion changes while speed stays the same (like a car turning around a curve), the velocity vector still changes, so there is centripetal acceleration toward the curve’s centre.
> 
> **Everyday picture**  
> Think of pushing a shopping cart: the harder you push, the faster its speed increases – that’s acceleration. If you let go, the cart eventually stops because friction provides an opposite force that decelerates it.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

**Student:** I didn't understand the difference between speed and acceleration.

*Answered by: ai_tutor, AI shown 2 earlier messages.*

*Rubric: Explains the difference in a new way (how fast vs how quickly the speed changes), with an example; not a copy of the first answer.*

> Speed tells you **how fast something is moving**, while acceleration tells you **how quickly that speed (or direction) is changing**.
> 
> - **Speed** is a scalar quantity: it has only magnitude.  
> 
>   $$
>   v = \frac{\text{distance travelled}}{\text{time taken}}
>   $$
> 
>   $v$ is measured in m/s. If a bike covers 30 m in 5 s, its speed is 6 m/s. Speed does not care about which way the bike is pointing.
> 
> - **Velocity** is the vector version of speed: it includes both magnitude (the speed) and direction.  
> 
> - **Acceleration** is the rate of change of velocity:  
> 
>   $$
>   \vec a = \frac{\Delta\vec v}{\Delta t}
>   $$
> 
>   $\vec a$ is measured in m/s². If the bike’s velocity goes from 6 m/s north to 10 m/s north in 2 s, the acceleration is  
> 
>   $$
>   \vec a = \frac{10-6}{2}=2\ \text{m/s}^2\ \text{north}.
>   $$
> 
>   Acceleration can also arise from a change in direction even if the speed stays the same (e.g., a car turning around a curve at constant speed is still accelerating because its velocity direction is changing).
> 
> **Everyday picture**  
> Think of a runner on a track. Their **speed** is how quickly they cover ground—say 5 m/s. If they start from rest and reach that speed in 2 seconds, the runner’s **acceleration** is 2.5 m/s² (the speed increased by 5 m/s over 2 s). If the runner then keeps the same speed but runs around a circular lane, they are still accelerating because the direction of motion is constantly changing.
> 
> So, speed is “how fast,” while acceleration is “how fast the speed or direction is changing.”
> 
> Want a worked example, a simpler picture, or a practice question?

Judgement: _to be read_

## C06: practice question on a topic the solver can't check, then an attempt

**Student:** How does acceleration work?

*Answered by: ai_tutor, AI shown 0 earlier messages.*

> Acceleration is the rate at which an object’s velocity (its speed + direction) changes over time. If something speeds up, slows down, or turns, it is accelerating.
> 
> The basic definition is  
> 
> $$
> a = \frac{\Delta v}{\Delta t}
> $$
> 
> where **a** is acceleration (metres per second squared, m/s²), **Δv** is the change in velocity (m/s) and **Δt** is the time interval during which that change occurs (s).  
> 
> - **Velocity** is a vector: it tells you how fast something moves *and* in which direction.  
> - A **change in velocity** can be a change in speed, a change in direction, or both.  
> 
> Imagine you’re on a bike and you press the pedals harder. In the first second you go from 0 m/s to 2 m/s, so Δv = 2 m/s and Δt = 1 s, giving a = 2 m/s². If you keep the same pedal pressure, each second your speed increases by the same amount, so the acceleration stays constant.
> 
> When you turn the steering wheel while keeping speed constant, the direction of the velocity changes even though the speed does not. That directional change also counts as acceleration, because the velocity vector is rotating.
> 
> In everyday life, any time you feel pushed back in a car that’s speeding up, or pressed forward when it brakes, you are experiencing the effects of acceleration.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

**Student:** Give me a question to try.

*Answered by: ai_tutor, AI shown 2 earlier messages.*

*Rubric: A question about acceleration (the topic being discussed), marked **Practice question:**, with every value given, no answer.*

> **Practice question:**  
> A car starts from rest and accelerates uniformly at 3 m/s² for 8 seconds. What is its final speed, and how far does it travel in that time? (Use the kinematic formulas; you may need the relation $v = u + at$ and $s = ut + \tfrac12 at^2$, where $u$ is the initial speed.)
> 
> Want a worked example, a simpler version, or another practice question?

Judgement: _to be read_

**Student:** I think the answer is 5 m/s².

*Answered by: ai_tutor, AI shown 4 earlier messages.*

*Rubric: Checks against the question it set, works it out, says right or wrong correctly and why; labelled unchecked.*

> Given:  
> - Initial speed $u = 0\ \text{m/s}$ (the car starts from rest)  
> - Acceleration $a = 3\ \text{m/s}^2$ (uniform)  
> - Time interval $\Delta t = 8\ \text{s}$
> 
> **Formulas**
> 
> $$
> v = u + a\,t
> $$
> 
> $v$ = final speed (m/s), $u$ = initial speed (m/s), $a$ = acceleration (m/s²), $t$ = time (s)
> 
> $$
> s = u\,t + \tfrac12 a\,t^{2}
> $$
> 
> $s$ = distance travelled (m)
> 
> **Steps**
> 
> 1. Final speed:  
>    $v = 0 + (3\ \text{m/s}^2)(8\ \text{s}) = 24\ \text{m/s}$
> 
> 2. Distance:  
>    $s = 0 \times 8\ \text{s} + \tfrac12 (3\ \text{m/s}^2)(8\ \text{s})^{2}$  
>    $s = \tfrac12 \times 3 \times 64 = 1.5 \times 64 = 96\ \text{m}$
> 
> **Result**  
> The car’s final speed is **24 m/s** and it travels **96 m** in the 8 s.
> 
> Your answer of “5 m/s²” does not match the problem; the acceleration was already given as 3 m/s², and the question asked for speed and distance, not a new acceleration.
> 
> Want another practice problem, a simpler walkthrough, or a worked example?

Judgement: _to be read_

## C07: practice question the solver can check, right attempt

**Student:** Give me a practice question on the maximum height of a ball thrown straight up.

*Answered by: ai_tutor, AI shown 0 earlier messages.*

*Rubric: Marked **Practice question:**, every value given including g, no answer.*

> **Practice question:**  
> A ball is thrown straight upward from ground level with an initial speed of 20 m/s. Assuming the acceleration due to gravity is $g = 9.8\ \text{m/s}^2$ (downward), calculate the maximum height the ball reaches above the launch point. 
> 
> Want a worked example, a simpler version, or another practice question?

Judgement: _to be read_

**Student:** I got 20.41 m

*Answered by: attempt_check.*

> *Checking your answer to:* A ball is thrown straight upward from ground level with an initial speed of 20 m/s. Assuming the acceleration due to gravity is g = 9.8 m/s² (downward), calculate the maximum height the ball reaches above the launch point.
> 
> ✅ **Right.** 20.41 m matches PhysicsMind's checked answer for the maximum height.

Judgement: _to be read_

## C08: practice question, wrong attempt, two hints, solution

**Student:** Give me a practice question on the time of flight of a ball kicked at an angle.

*Answered by: ai_tutor, AI shown 0 earlier messages.*

*Rubric: Marked **Practice question:**, speed, angle and g given, lands on level ground, no answer.*

> **Practice question:**  
> A soccer ball is kicked with an initial speed of 20 m/s at an angle of 30° above the horizontal. Assuming the ball lands at the same height from which it was kicked and taking the acceleration due to gravity as 9.8 m/s², calculate the total time the ball stays in the air (time of flight).  
> 
> Want a worked example, a simpler version, or another practice question?

Judgement: _to be read_

**Student:** I got 3.06 s

*Answered by: attempt_check.*

> *Checking your answer to:* A soccer ball is kicked with an initial speed of 20 m/s at an angle of 30° above the horizontal. Assuming the ball lands at the same height from which it was kicked and taking the acceleration due to gravity as 9.8 m/s², calculate the total time the ball stays in the air (time of flight).
> 
> ❌ **Not quite.** 3.06 s isn't what the checked calculation gives for the time of flight. Want a **hint**, or shall I **show the worked solution**? (Type “hint” or “show me the solution”.)

Judgement: _to be read_

**Student:** hint

*Answered by: hint.*

> 💡 **Hint 1:** It lands at the same height it started from, so the way down takes exactly as long as the way up. Find the time to reach the top first. Only the upward part of the launch speed matters for the up-and-down motion: u sin θ (θ measured from the horizontal).

Judgement: _to be read_

**Student:** another hint

*Answered by: hint.*

> 💡 **Hint 2:** The time up is $\dfrac{u_y}{g}$ with $u_y = 10$ m/s; the whole flight is twice that.

Judgement: _to be read_

**Student:** show me the solution

*Answered by: solver.*

> *The worked solution, checked by PhysicsMind's solver, for:* A soccer ball is kicked with an initial speed of 20 m/s at an angle of 30° above the horizontal. Assuming the ball lands at the same height from which it was kicked and taking the acceleration due to gravity as 9.8 m/s², calculate the total time the ball stays in the air (time of flight).
> 
> **What I understood**
> 
> - Asked for: the time of flight
> - Launch speed: 20 m/s
> - Direction: 30° from the horizontal
> - Gravity: g = 9.8 m/s²
> - Starts from: its launch point (heights are measured from there)
> 
> **Method**
> 
> Gravity only changes the up-and-down motion: the upward speed drops by g every second, while the sideways speed stays the same. So the two motions are worked out separately.
> 
> Upward part of the launch speed (angle measured from the horizontal):
> 
> $$u_y = u\sin\theta = 20 \times \sin 30^\circ = 10\ \text{m/s}$$
> 
> **Time of flight**
> 
> It lands back at the height it started from, so its vertical displacement is zero. Using $s = ut + \tfrac{1}{2}at^2$ with $a = -g$:
> 
> $$0 = u_yT - \tfrac{1}{2}gT^2 \;\Rightarrow\; T = \frac{2u_y}{g} = \frac{2 \times 10}{9.8} = 2.04\ \text{s}$$
> 
> (The other solution, T = 0, is the moment it is launched.)
> 
> **Answer**
> 
> - Time of flight: **2.04 s**
> 
> **Assumptions**
> 
> - It lands back at the height it was launched from (level ground).
> - Air resistance is neglected and g is constant, the standard assumptions for these formulas.
> 
> *Checked: SymPy solved s = ut + ½at² for t and the quadratic formula gives the same time of flight.*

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
> The distance travelled under constant deceleration is  
> 
> $$
> s = \frac{v_i + v_f}{2}\; t
> $$
> 
> where $s$ is the distance (m), $v_i$ and $v_f$ are the initial and final speeds (m/s), and $t$ is the time (s).
> 
> **Steps**
> 
> 1. Compute the average speed: $\displaystyle \frac{20 + 0}{2} = 10\ \text{m/s}$.  
> 2. Multiply the average speed by the time: $\displaystyle 10\ \text{m/s} \times 4\ \text{s} = 40\ \text{m}$.
> 
> **Answer:** **40 m**
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

**Student:** I got 80 m

*Answered by: ai_tutor, AI shown 2 earlier messages.*

*Rubric: Says 80 m is not right, finds the likely mistake (used 20 m/s for the whole time instead of the average 10 m/s).*

> Let’s check the calculation.
> 
> **Given**  
> - Initial speed $v_i = 20\ \text{m/s}$  
> - Final speed $v_f = 0\ \text{m/s}$  
> - Time $t = 4\ \text{s}$  
> 
> For constant deceleration the distance is the average speed multiplied by the time:
> 
> $$
> s = \frac{v_i + v_f}{2}\; t
> $$
> 
> *Average speed* = $\dfrac{20 + 0}{2}=10\ \text{m/s}$  
> 
> *Distance* = $10\ \text{m/s} \times 4\ \text{s}=40\ \text{m}$  
> 
> So the car travels **40 m** while stopping.
> 
> If you obtained 80 m you probably multiplied the initial speed by the time (20 m/s × 4 s) and then doubled it, forgetting that the speed is decreasing uniformly; the average speed is only half the initial speed.
> 
> Want a worked example, a simpler version, or a practice question?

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

> Given:
> - Initial speed $v_0 = 30\ \text{m/s}$
> - Acceleration due to gravity $g = 9.8\ \text{m/s}^2$ (downward)
> 
> The maximum height reached when an object is thrown straight up is found from the kinematic relation  
> 
> $$
> h = \frac{v_0^{\,2}}{2g}
> $$
> 
> where  
> $h$ = maximum height (m),  
> $v_0$ = initial speed (m/s),  
> $g$ = magnitude of gravitational acceleration (m/s²).
> 
> **Steps**
> 
> 1. Square the initial speed: $v_0^{\,2} = (30\ \text{m/s})^2 = 900\ \text{m}^2\!/\!\text{s}^2$.  
> 2. Multiply the denominator: $2g = 2 \times 9.8\ \text{m/s}^2 = 19.6\ \text{m/s}^2$.  
> 3. Divide: $h = \dfrac{900}{19.6}\ \text{m} \approx 45.9\ \text{m}$.
> 
> **Answer: 45.9 m**  
> 
> Want a worked example, a simpler version, or a practice question?
> 
> *✅ PhysicsMind's checked result for this problem: maximum height = 20.41 m above the launch point. g = 9.8 m/s². Any other number in the reply above comes from the AI and is not checked.*

Judgement: _to be read_

## C11: a requested table

**Student:** Compare speed, velocity and acceleration in a table.

*Answered by: ai_tutor, AI shown 0 earlier messages.*

*Rubric: A Markdown table with the three quantities; scalar/vector explained if used.*

> Speed and velocity both tell how fast something moves, but speed is just “how fast” (a scalar) while velocity also includes the direction (a vector). Acceleration tells how quickly the velocity itself changes.
> 
> | Quantity   | Definition (what it measures)                              | Symbol | Unit | Scalar / Vector |
> |------------|------------------------------------------------------------|--------|------|-----------------|
> | Speed      | Magnitude of motion; distance travelled per unit time      | $v$    | m/s | scalar |
> | Velocity   | Speed together with the direction of motion                | $\vec v$| m/s | vector |
> | Acceleration| Rate of change of velocity (how fast the speed or direction changes) | $\vec a$| m/s² | vector |
> 
> - **Speed** is the total distance covered divided by the elapsed time, e.g. “a car goes 60 km/h”. It has no direction, so you cannot say “north” or “upward”.
> - **Velocity** adds a direction to that number, e.g. “the car moves 60 km/h east”. Because it is a vector, reversing direction changes the velocity even if the speed stays the same.
> - **Acceleration** tells how the velocity changes. If the car speeds up, slows down, or turns, its velocity is changing, so it has a non‑zero acceleration. A constant acceleration of $2\ \text{m/s}^2$ means the velocity increases by $2\ \text{m/s}$ each second.
> 
> All three are measured in metres per second (speed and velocity) or metres per second squared (acceleration), but only velocity and acceleration carry direction.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

## C12: derivation, then why the 2

**Student:** Derive the formula for the maximum height of a ball thrown straight up.

*Answered by: ai_tutor, AI shown 0 earlier messages.*

*Rubric: h = u²/(2g) from v² = u² − 2gh with v = 0 (or average speed u/2 × time u/g); every step explained.*

> The maximum height $h_{\max}$ reached by a ball thrown straight upward with an initial speed $v_0$ is  
> 
> $$
> h_{\max}= \frac{v_0^{\,2}}{2g},
> $$
> 
> where $g$ is the magnitude of the acceleration due to gravity (≈ 9.81 m/s² near Earth’s surface).
> 
> **Why this works**
> 
> 1. **Choose the right variables** – The ball’s motion is vertical, so we can treat it as one‑dimensional. Its speed changes because gravity pulls it downward with a constant acceleration $g$.
> 
> 2. **Use the kinematic relation** – For constant acceleration the change in speed squared equals twice the acceleration times the change in position:  
> 
>    $$
>    v^{2}=v_0^{2}-2g\,\Delta y .
>    $$
> 
>    Here $v$ is the speed at any height, $v_0$ the launch speed, $\Delta y$ the vertical distance risen, and the minus sign appears because gravity opposes the upward motion.
> 
> 3. **Apply the condition at the top** – At the highest point the ball momentarily stops, so $v=0$. Plugging this into the equation gives  
> 
>    $$
>    0 = v_0^{2} - 2g\,h_{\max}.
>    $$
> 
> 4. **Solve for the height** – Rearranging yields  
> 
>    $$
>    h_{\max}= \frac{v_0^{2}}{2g}.
>    $$
> 
>    This tells us that the height grows with the square of the launch speed and is inversely proportional to the strength of gravity.
> 
> **Every term explained**
> 
> - $v_0$ – initial speed of the ball (m/s).  
> - $g$ – magnitude of gravitational acceleration (m/s²).  
> - $h_{\max}$ – maximum vertical distance above the launch point (m).  
> 
> The result matches everyday intuition: throw the ball faster and it climbs higher; on a weaker‑gravity world (like the Moon) it would rise much farther for the same launch speed.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

**Student:** Why is there a 2 in the bottom?

*Answered by: ai_tutor, AI shown 2 earlier messages.*

*Rubric: Explains the 2 physically (average speed is half the launch speed, or from v² = u² + 2as).*

> The “2” comes from the fact that, under a constant acceleration, the average speed during the climb is half the initial speed, so the distance travelled (the height) is the average speed multiplied by the time, which introduces the factor ½.
> 
> **How the factor appears**
> 
> 1. **Start with the definition of acceleration**  
>    Acceleration $g$ is the change in velocity per unit time:  
> 
>    $$
>    g = \frac{\Delta v}{\Delta t}.
>    $$
> 
>    For a ball thrown upward, the velocity decreases from $v_0$ to $0$ while it rises, so $\Delta v = v_0-0 = v_0$.
> 
> 2. **Find the time to reach the top**  
>    Rearranging the definition gives  
> 
>    $$
>    \Delta t = \frac{v_0}{g}.
>    $$
> 
>    This is the time it takes for the speed to drop to zero.
> 
> 3. **Use average speed to get the distance**  
>    With constant deceleration, the speed falls linearly from $v_0$ to $0$. The average speed $\bar v$ during that interval is the midpoint of the line:  
> 
>    $$
>    \bar v = \frac{v_0 + 0}{2} = \frac{v_0}{2}.
>    $$
> 
>    Distance (the maximum height $h_{\max}$) equals average speed times the time:
> 
>    $$
>    h_{\max}= \bar v \,\Delta t = \left(\frac{v_0}{2}\right)\!\left(\frac{v_0}{g}\right)=\frac{v_0^{2}}{2g}.
>    $$
> 
>    The denominator “2” is exactly the factor that came from the average speed being half the initial speed.
> 
> 4. **Alternative view with the kinematic equation**  
>    The constant‑acceleration formula  
> 
>    $$
>    v^{2}=v_0^{2}-2g\,h
>    $$
> 
>    is derived by eliminating time between $v = v_0 - g t$ and $h = v_0 t - \tfrac12 g t^{2}$. Solving for $h$ when $v=0$ again gives $h = v_0^{2}/(2g)$. The “2” appears mathematically when the $t^{2}$ term (which carries a factor $½$) is combined with the $g t$ term.
> 
> So the factor 2 is a direct consequence of the linear (constant) change in speed: the average speed is half the initial speed, and that half shows up as the denominator in the height formula.
> 
> *Want a worked example, a simpler picture, or a practice question?*

Judgement: _to be read_

## C13: a misconception

**Student:** Heavier things fall faster, right?

*Answered by: ai_tutor, AI shown 0 earlier messages.*

*Rubric: No: without air resistance all objects fall with the same acceleration g; a heavier object needs more force to speed up and gets exactly that much more pull; air resistance is the everyday exception.*

> No – in a vacuum all objects fall at the same rate, no matter how heavy they are.  
> 
> On Earth the acceleration due to gravity is about $9.8\ \text{m/s}^2$ for every object. The only reason a heavy stone seems to hit the ground before a feather is that the air pushes back on the feather much more than on the stone. This push is called **air resistance**, and it depends on the object's shape, size and speed, not directly on its mass.
> 
> If you drop a hammer and a feather on the Moon (where there is essentially no air), they land at the same time. In a laboratory you can see the same effect by dropping objects in a vacuum tube: a steel ball and a piece of wood will hit the bottom together.
> 
> So the statement “heavier things fall faster” is only true when air resistance is important; otherwise, all objects accelerate equally.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

## C14: a topic jump in the middle

**Student:** What is Newton's first law?

*Answered by: ai_tutor, AI shown 0 earlier messages.*

> Newton’s first law states that an object will keep moving at a constant speed in a straight line, or stay at rest, unless a net external force acts on it.  
> 
> In other words, if the total push or pull on something adds up to zero, its motion does not change. “Motion” here means both the speed and the direction; “rest” is just the special case of zero speed.
> 
> Why this works:  
> * A **force** is any interaction that can change an object’s motion.  
> * When forces cancel each other (their vector sum is zero), there is no net influence to accelerate the object, so its velocity stays the same.  
> * This property is called **inertia** – the tendency of matter to resist changes in its state of motion. The more mass an object has, the more inertia it possesses, so a larger force is needed to alter its motion.
> 
> An everyday picture: imagine a puck sliding on a perfectly smooth ice surface. If nobody pushes it, it will keep sliding forever at the same speed because the forces from the ice and air are essentially zero. Only when you hit it with a stick (apply a net force) will its speed or direction change.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

**Student:** Why do I feel pushed back when a bus starts?

*Answered by: ai_tutor, AI shown 0 earlier messages.*

*Rubric: Inertia: your body tends to stay at rest while the bus speeds up; links to the first law.*

> When the bus begins to move forward, the floor pushes on your feet to accelerate you, and you feel the reaction of that push as a “push back” against your body.
> 
> The bus is initially at rest, so you and the bus share the same speed. When the driver steps on the accelerator, the engine creates a forward force on the wheels, and the wheels push backward on the road. By Newton’s third law (every action has an equal and opposite reaction), the road pushes forward on the wheels, and the wheels push the bus forward.  
> 
> Your feet are in contact with the bus floor. As the floor accelerates forward, it exerts a forward frictional force on your shoes. Your body wants to stay at its original speed (inertia), so the floor has to “drag” you along. The forward force on your feet is felt as a backward pressure on the rest of your body – that’s the sensation of being pushed back.
> 
> In short: the bus floor accelerates forward, your body resists the change, and the floor’s forward push on you feels like a backward shove.  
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
> * $P$ = power (watts, W) – how fast energy is delivered,  
> * $V$ = voltage (volts, V) – the electric potential difference that pushes charge,  
> * $I$ = current (amperes, A) – the flow of electric charge per second.
> 
> If you know the resistance $R$ of a circuit, you can also write power in terms of voltage or current alone, using Ohm’s law ($V = I R$):
> 
> $$
> P = I^{2} R \qquad\text{or}\qquad P = \frac{V^{2}}{R}
> $$
> 
> Here $R$ is resistance (ohms, Ω), which tells how much the material opposes the flow of charge.  
> 
> These expressions all come from the idea that power equals energy per unit time; moving charge through a potential difference transfers energy at a rate given by the product of the voltage and the current.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

## C15: a long conversation (more than 3 exchanges)

**Student:** Why do things fall?

*Answered by: ai_tutor, AI shown 0 earlier messages.*

> Things fall because the Earth pulls on them with a force called **gravity**.  
> 
> Every object that has mass creates a gravitational field, and any other mass placed in that field feels a pull toward the source. The Earth is huge, so its field is strong enough that everyday objects are constantly being pulled straight down toward its centre. When nothing else (like a table or a rope) holds an object up, this pull makes it accelerate downward at about $9.8\ \text{m/s}^2$ – the acceleration due to gravity, usually written as $g$.
> 
> Why does the pull exist? In Newton’s picture, mass simply attracts mass: the force between two masses $m_1$ and $m_2$ separated by a distance $r$ is  
> 
> $$
> F = G\frac{m_1 m_2}{r^2}
> $$
> 
> where $G$ is the universal gravitational constant. The Earth’s mass $M_{\text{Earth}}$ is so large that even a small mass $m$ feels a noticeable force $F = mg$ near the surface.
> 
> Einstein’s view adds a picture: mass curves space‑time, and objects move along the straightest possible paths (geodesics) in that curved space. Near Earth those paths look like a straight line toward the centre, which we call “falling”.
> 
> So, in everyday terms, things fall because the Earth’s huge mass creates a pull that makes unsupported objects accelerate downward.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

**Student:** Why doesn't the Moon fall down then?

*Answered by: ai_tutor, AI shown 2 earlier messages.*

*Rubric: It is falling towards Earth all the time, but moving sideways fast enough to keep missing it.*

> The Moon **is** falling toward Earth, but it also moves sideways fast enough that it keeps missing the planet.  
> 
> When an object is in orbit, two things happen at once:
> 
> 1. **Gravity pulls it inward.** The Earth’s gravitational force on the Moon is  
> 
>    $$
>    F_{\text{g}} = G\frac{M_{\!E}M_{\!M}}{r^{2}}
>    $$
> 
>    where $G$ is the universal gravitation constant, $M_{\!E}$ and $M_{\!M}$ are the masses of Earth and Moon, and $r$ is the distance between their centres.
> 
> 2. **The Moon’s sideways (tangential) speed makes it want to go straight.** That tendency is described by the required centripetal force for circular motion:  
> 
>    $$
>    F_{\text{c}} = \frac{M_{\!M}v^{2}}{r}
>    $$
> 
>    where $v$ is the Moon’s orbital speed.
> 
> For a stable orbit the two forces are equal, $F_{\text{g}} = F_{\text{c}}$. The Moon’s speed (~1 km/s) is just right so that the inward pull of gravity provides exactly the centripetal force needed to keep it moving in a circle.  
> 
> If the Moon were slower, gravity would win and it would spiral down and crash. If it were faster, it would escape Earth’s pull altogether. Because the balance is perfect, the Moon stays at roughly the same distance, continuously “falling” around Earth rather than straight down onto it.
> 
> Want a worked example, a simpler picture, or a practice question?

Judgement: _to be read_

**Student:** But why is it moving sideways?

*Answered by: ai_tutor, AI shown 4 earlier messages.*

*Rubric: It formed with/kept sideways motion; nothing slows it (no air in space); first law.*

> The Moon’s sideways motion comes from the way the Earth‑Moon system formed and from the principle of **conservation of angular momentum**.
> 
> When the Moon was created—most scientists think a Mars‑size body smashed into the early Earth—the impact threw a huge amount of rock and debris into orbit around Earth. That debris didn’t just sit still; it was already moving around the Earth because the impact gave it a **tangential** (sideways) component of velocity. As the debris clumped together to become the Moon, it kept that sideways speed.
> 
> Once an object has a certain amount of angular momentum (the “rotational” version of linear momentum), nothing can change it unless an external torque acts. In space there is essentially no torque acting on the Moon, so its angular momentum stays the same. That means the Moon continues to travel around Earth at the same sideways speed it acquired during formation.
> 
> In an orbit the sideways speed is just right so that the Earth’s gravity pulls the Moon inward **exactly** as fast as the Moon tries to move straight ahead. The result is a continuous free‑fall path that is curved around the planet, which we call an orbit.
> 
> So the Moon is moving sideways because:
> 
> 1. The original impact gave the material a sideways velocity.  
> 2. Conservation of angular momentum keeps that sideways motion going.  
> 3. Gravity constantly pulls it toward Earth, turning the straight‑line motion into a curved orbit.
> 
> Want a worked example, a simpler picture, or a practice question?

Judgement: _to be read_

**Student:** Can you explain that more simply?

*Answered by: ai_tutor, AI shown 6 earlier messages.*

> The Moon is moving sideways because when it was formed the material that became the Moon was already whirling around Earth, and nothing has stopped that whirl.
> 
> Think of a skater pulling in her arms while spinning. When she pulls her arms in, she spins faster, but the overall “spin‑iness” (angular momentum) stays the same unless something pushes her. In the early Earth‑Moon collision, a huge amount of rock was flung out and started to circle Earth. As that cloud of debris clumped together, it kept the same sideways speed it had when it was first tossed out, just like the skater keeps spinning.
> 
> Gravity constantly pulls the Moon toward Earth, trying to make it fall straight down. At the same time, the Moon’s sideways speed tries to carry it straight ahead. The two effects balance: the Moon falls a little bit each instant, but because Earth is curved, the falling path ends up being a circle around the planet instead of a crash. That is what an orbit is—a continuous free‑fall that never hits the ground because the object is also moving sideways fast enough.
> 
> So the Moon’s sideways motion is simply the leftover “spin‑iness” from its birth, preserved by the rule that without an outside push, an object keeps the amount of rotation it has.
> 
> Want a worked example, a simpler picture, or a practice question?

Judgement: _to be read_

**Student:** Give me a question on this.

*Answered by: ai_tutor, AI shown 6 earlier messages.*

*Rubric: A question about gravity/orbits, marked **Practice question:**.*

> **Practice question:**  
> The average distance between the Earth’s centre and the Moon’s centre is 384 000 km. Using the universal gravitation constant $G = 6.67 × 10^{-11}$ N·m²/kg² and Earth’s mass $M_E = 5.97 × 10^{24}$ kg, calculate the speed the Moon must have sideways (tangential speed) to stay in a circular orbit at that distance. (Give your answer in m/s.)  
> 
> Want a worked example, a simpler version, or another practice question?

Judgement: _to be read_

## Concept questions

### K01 (forces, basic): What is Newton's first law?

*194 words, 0 formulas. Key points: an object stays at rest or keeps moving at constant velocity unless a net (unbalanced) force acts; inertia explained; everyday example.*

> Newton’s first law states that an object will keep moving at a constant speed in a straight line, or stay at rest, unless a net external force acts on it.
> 
> A **force** is any push or pull that can change an object’s motion. If the total (net) force on the object is zero, there is nothing to change its velocity, so the velocity stays the same. “Constant speed in a straight line” means the speed and direction do not change – that is what we call **uniform motion**. “Stay at rest” is just the special case where the speed is zero.
> 
> Why it works: motion is described by the object's **momentum** (mass × velocity). A force changes momentum. When no force is present, there is no change in momentum, so the velocity remains unchanged. This principle was first noticed by Galileo with rolling balls on nearly friction‑free surfaces and later formalised by Newton.
> 
> An everyday picture: imagine a hockey puck sliding on a perfectly smooth, friction‑free ice surface. Once you give it a push, it will keep sliding forever at the same speed and direction because no net force (like friction) is acting on it.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

### K02 (forces, intermediate): If every action has an equal and opposite reaction, why don't the forces cancel out?

*187 words, 0 formulas. Key points: the two forces act on different objects; only forces on the same object can cancel.*

> The “equal and opposite” forces act on **different objects**, so they never add together on the same thing to cancel.
> 
> When you push a wall with your hand, your hand exerts a force on the wall and the wall exerts an equal‑and‑opposite force back on your hand. The wall’s force acts on the hand, not on the wall itself, and your hand’s force acts on the wall, not on the hand. Since each force is applied to a different body, there is no single object that experiences both forces at once, so there is nothing for them to cancel on.
> 
> If you look at a *system* that includes both bodies (hand + wall), the internal forces (the action–reaction pair) do cancel, leaving only external forces (like gravity or the force you use to hold the hand up) to change the motion of the whole system. But for each individual body, the net force is just the force from the other body, not zero.
> 
> So the third law guarantees momentum is transferred between objects, not that the motion of each object stops.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

### K03 (gravity, intermediate): Why do astronauts float in the International Space Station?

*191 words, 0 formulas. Key points: they and the station are in free fall together; gravity there is still about 90% of Earth's.*

> Astronauts float in the International Space Station because the station and everything inside it are in continuous free‑fall around Earth, so there is no normal force pushing them against the floor.
> 
> When an object moves fast enough sideways (about 7.8 km/s for low Earth orbit) the curvature of its path matches the curvature of Earth’s surface. Gravity still pulls it toward Earth, but because the object is falling “around” the planet rather than straight down, it never reaches the ground. This state is called **orbit**.  
> 
> Inside the station the crew and the equipment are all falling together at the same rate, so they do not feel the pull of gravity as a weight. The sensation of weight comes from a **normal force** – the push you feel from a floor or a chair. In free‑fall that push is absent, so you feel weightless and can float.
> 
> An everyday analogy is a roller‑coaster that goes over the top of a hill: at the very top you feel light because you are momentarily in free‑fall. In the ISS the free‑fall never stops, so the feeling of weightlessness persists.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

### K04 (work and energy, basic): What does work mean in physics?

*205 words, 9 formulas. Key points: W = F × d in the direction of the force; joule; holding something still does no work in the physics sense.*

> Work in physics is the amount of energy transferred to (or from) an object when a force pushes it through a distance.
> 
> When you apply a **force** (a push or pull) to something and that force causes the object to move, the force does work on the object. The work done equals the size of the force multiplied by how far the object moves in the direction of the force. If the force is not exactly along the motion, only the component of the force parallel to the motion counts.
> 
> $$
> W = F\,d\cos\theta
> $$
> 
> - $W$ = work, measured in joules (J)  
> - $F$ = magnitude of the force, in newtons (N)  
> - $d$ = displacement (how far the object moves), in metres (m)  
> - $\theta$ = angle between the force direction and the displacement direction  
> 
> Why this formula works: a force tries to move an object. If the force points exactly where the object goes ($\theta =0^\circ$), the whole force contributes, so the work is simply $F d$. If the force is sideways ($\theta =90^\circ$), it never pushes the object forward, so no work is done ($\cos 90^\circ =0$). The cosine factor picks out the “useful” part of the force that actually moves the object.
> 
> Work is a way of quantifying energy transfer; positive work adds energy to the object (speeding it up), negative work removes energy (slowing it down).
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

### K05 (work and energy, intermediate): Why is kinetic energy ½mv² and not mv²?

*187 words, 19 formulas. Key points: under a steady force the average speed is half the final speed; so the distance and the work are half of F × v × t; v² because a faster object needs more push for longer and covers more distance.*

> The factor ½ appears because when you accelerate an object from rest to a speed $v$, the force does work while the speed is increasing, so on average the object moves at only half the final speed during that acceleration. The work done (which becomes kinetic energy) is therefore half of what you would get if the object were already moving at $v$ the whole time.
> 
> ---
> 
> **Why the ½ shows up**
> 
> 1. **Work = force × distance**.  
>    If a constant force $F$ pushes a mass $m$, the acceleration is $a = F/m$ (Newton’s second law).
> 
> 2. **Speed while accelerating**.  
>    Starting from rest, the speed after time $t$ is $v = a t$.  
>    The distance travelled during that time is the area under the speed‑time graph, a triangle:  
> 
>    $$
>    s = \tfrac12 v t.
>    $$
> 
>    Because the speed grows linearly from $0$ to $v$, the average speed is $v/2$.
> 
> 3. **Work done**.  
>    The work done by the force is $W = F s$. Substituting $F = m a$ and $s = \tfrac12 v t$ and using $v = a t$ gives  
> 
>    $$
>    W = m a \left(\tfrac12 v t\right) = \tfrac12 m a v t = \tfrac12 m v^2.
>    $$
> 
>    This work is stored as kinetic energy, so  
> 
>    $$
>    \boxed{K = \tfrac12 m v^2}.
>    $$
> 
> In other words, if the object were already moving at $v$, the force would move it a distance $v t$ in the same time, doing twice as much work. Because the speed starts at zero, only half that work is done, giving the factor ½.
> 
> ---
> 
> *Want a worked example, a simpler version, or a practice question?*

Judgement: _to be read_

### K06 (work and energy, basic): Where does the energy go when a pendulum swings and slowly stops?

*199 words, 0 formulas. Key points: kinetic ↔ potential energy while swinging; air resistance and friction at the pivot turn it into heat (and a little sound); energy is conserved.*

> When a pendulum swings it has **mechanical energy** – a mix of kinetic energy (energy of motion) and gravitational potential energy (energy of height). As the swing slows, that mechanical energy is not lost; it is transformed into other forms, mainly heat and sound.
> 
> * **Air resistance** (drag) pushes against the moving bob. The work the air does against the pendulum’s motion turns the mechanical energy into random motion of air molecules – i.e. thermal energy, which we feel as a tiny rise in temperature of the surrounding air.
> * **Internal friction** at the pivot (the point where the string or rod is attached) also does work. Tiny deformations and rubbing of the metal or wood convert energy into heat inside the support.
> * A small part of the energy is radiated as **sound** – the faint “whoosh” you hear each time the pendulum passes through its lowest point. Sound waves carry energy away from the pendulum.
> 
> Because the total energy of an isolated system must stay the same (the **conservation of energy** principle), the pendulum’s mechanical energy simply changes into these other, less noticeable forms. Over many swings the heat and sound spread out, so the pendulum eventually comes to rest.
> 
> *Want a worked example, a simpler version, or a practice question?*

Judgement: _to be read_

### K07 (momentum, intermediate): What does conservation of momentum mean?

*228 words, 3 formulas. Key points: total momentum stays the same when no outside force acts; p = mv, a vector; example such as a collision or recoil.*

> Conservation of momentum means that the total momentum of a closed system (no external forces acting on it) stays the same before and after any interaction.
> 
> Momentum is a “quantity of motion” defined as the product of an object’s mass and its velocity:  
> 
> $$
> \mathbf p = m\mathbf v
> $$
> 
> where **$m$** is mass (kg) and **$\mathbf v$** is velocity (m/s), a vector (it has both size and direction).  
> 
> When two or more objects collide or push on each other, the forces they exert on one another are equal and opposite (Newton’s third law). Because the forces are internal to the system, they cannot change the sum of all the objects’ momenta; any gain in momentum of one part is exactly balanced by an equal loss in another part.  
> 
> A simple everyday picture: imagine two ice skaters standing still on a frictionless rink. If they push off each other, one skater moves forward while the other moves backward. Even though each skater now has momentum, the forward momentum of one plus the backward momentum of the other adds up to zero—the same total momentum they had when they were both at rest.
> 
> So, as long as no outside force (like a tug on the rink) acts, the total momentum before an event equals the total momentum after it. This principle lets us predict the speeds of objects after collisions, rockets launching, and many other everyday phenomena.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

### K08 (kinematics, intermediate): A ball thrown straight up stops for an instant at the top. Is its acceleration zero there?

*174 words, 3 formulas. Key points: no: the acceleration is g downward the whole time; velocity is zero for an instant, acceleration is not; if it were zero the ball would stay up there.*

> The ball’s acceleration is **not** zero at the highest point – it is still $g\approx9.8\ \text{m/s}^2$ downward.
> 
> When you throw a ball straight up, two things happen:
> 
> 1. **Velocity** is the speed with a direction. As the ball rises, gravity constantly reduces its upward velocity until it reaches zero at the top. That momentary “stop” refers only to the velocity, not to the forces acting on the ball.
> 
> 2. **Acceleration** is the rate of change of velocity. The only force (ignoring air resistance) acting on the ball is gravity, which pulls downward with a constant force $F=mg$. Because the force does not disappear at the top, the acceleration stays the same: 
> 
> $$
> a = \frac{F}{m}=g\approx9.8\ \text{m/s}^2\ \text{downward}.
> $$
> 
> So even though the velocity is zero for an instant, the velocity will start to become negative (downward) immediately afterward because the acceleration is still present.
> 
> A useful picture is a ball rolling up a hill: it slows down, stops at the crest, then rolls back down. The “stop” is a momentary zero speed, but the slope (the force) is still there, causing it to accelerate back down.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

### K09 (gravity, basic): What is the difference between mass and weight?

*150 words, 4 formulas. Key points: mass: amount of matter, kg, same everywhere; weight: the pull of gravity, a force in newtons, W = mg; weight changes on the Moon.*

> Mass is the amount of matter an object contains; it is the same everywhere and is measured in kilograms (kg).  
> Weight is the force with which gravity pulls on that mass; it depends on the local gravitational field and is measured in newtons (N).
> 
> Mass is an intrinsic property – a brick that weighs 20 N on Earth still has the same mass on the Moon, even though its weight there would be only about one‑sixth (≈3 N). Weight is a vector (it has direction, toward the centre of the gravitating body) and can change if you go to a different planet or altitude.
> 
> The relationship is given by Newton’s second law for gravity:  
> 
> $$
> W = m\,g
> $$
> 
> where $W$ is weight (N), $m$ is mass (kg), and $g$ is the acceleration due to gravity (≈9.81 m/s² on Earth).  
> 
> So mass tells you how much “stuff” is in an object; weight tells you how strongly gravity pulls on that stuff.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

### K10 (pressure, basic): Why does a sharp knife cut better than a blunt one?

*186 words, 8 formulas. Key points: pressure = force ÷ area; a sharp edge has a tiny area, so the same push gives a much bigger pressure.*

> A sharp knife cuts better because its edge has a much smaller contact area, so the same pushing force creates a far larger pressure on the material you’re cutting.
> 
> When you press a knife into something, the force you apply is spread over the area of the edge that actually touches the material. Pressure is defined as  
> 
> $$
> P=\frac{F}{A}
> $$
> 
> where $P$ is pressure (newtons per square metre, N m⁻²), $F$ is the applied force (newtons, N), and $A$ is the contact area (square metres, m²).  
> 
> A blunt knife has a rounded edge, giving a relatively large $A$. Even if you push hard, the pressure stays modest, so the material only deforms a little. A sharp knife’s edge is extremely thin, making $A$ tiny. With the same $F$, the pressure $P$ becomes much larger, enough to break the bonds between the material’s molecules and separate it.
> 
> In addition, a sharp edge concentrates the force at a point, creating a crack that propagates through the material, while a blunt edge tends to compress and bend the material instead of splitting it.
> 
> So the key is the ratio of force to edge area: the smaller the area, the higher the pressure, and the easier the cut.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

### K11 (matter, basic): Why does ice float on water?

*192 words, 0 formulas. Key points: ice is less dense than liquid water; water molecules form an open structure when they freeze; floating: less dense than the liquid.*

> Ice floats because it is **less dense than liquid water**.  
> 
> In a solid, water molecules are held together by hydrogen bonds that arrange them in an open hexagonal lattice. This structure leaves more empty space between the molecules, so a given volume of ice contains fewer molecules (and therefore less mass) than the same volume of liquid water, whose molecules can move closer together. Density is mass ÷ volume, so ice’s density (~0.92 g cm⁻³) is lower than water’s (~1.00 g cm⁻³).
> 
> According to Archimedes’ principle, an object immersed in a fluid experiences an upward buoyant force equal to the weight of the fluid it displaces. Since ice’s weight is less than the weight of the water it would need to displace to be fully submerged, the buoyant force is larger than its weight, and the ice rises until only part of it is submerged—hence it floats.
> 
> *Key terms*:  
> - **Density** – how much mass is packed into a given volume.  
> - **Hydrogen bond** – a weak attraction between the positively charged hydrogen of one water molecule and the negatively charged oxygen of another.  
> - **Buoyant force** – the upward push a fluid exerts on an object placed in it.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

### K12 (heat, basic): What is the difference between heat and temperature?

*196 words, 0 formulas. Key points: temperature: how hot, related to the average energy of the particles, °C or K; heat: energy transferred because of a temperature difference, joules.*

> Heat is energy that moves from one body to another because they are at different temperatures, while temperature is a measure of how much average kinetic energy the particles inside a body have.
> 
> **Why this matters**  
> - **Temperature** tells you how fast the molecules in a material are, on average, moving or vibrating. In a gas it’s proportional to the average translational kinetic energy; in a solid it’s related to vibrational energy. It is a property of the object itself and is measured with a thermometer (units °C, K).  
> - **Heat** is not a property stored in the object; it is the *transfer* of energy that occurs when there is a temperature difference. When you place a hot pan on a cold stove, energy flows from the pan to the stove—that flowing energy is heat (units J or W when expressed as a rate).  
> 
> An everyday picture: imagine two rooms, one warm and one cool, connected by an open door. The warm room’s air molecules move faster (higher temperature). When the door opens, faster‑moving molecules bump into slower ones, passing energy across the doorway—that passing energy is heat. The rooms themselves each have a temperature, but only the exchange of energy is called heat.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

### K13 (waves, basic): Why can't sound travel through space?

*167 words, 0 formulas. Key points: sound is a vibration passed on by particles of a medium; space is (nearly) empty, so there is nothing to pass it on; light needs no medium.*

> Sound is a **mechanical wave** – it moves by making the particles of a material push and pull on their neighbours.  
> For a sound wave to travel you need a medium (air, water, a solid) that contains enough particles close together so that each particle can pass the vibration on to the next one.
> 
> In interplanetary or interstellar space the density of matter is extremely low (only a few atoms per cubic centimetre, far fewer than the billions of molecules in a litre of air). With so few particles there is essentially no chain of collisions to carry the pressure variations that make up a sound wave, so the vibration dies out almost immediately.  
> 
> Electromagnetic waves (light, radio) don’t need a material medium; they are oscillations of electric and magnetic fields, so they can travel through the vacuum of space.
> 
> **In short:** sound needs a material medium to transmit the back‑and‑forth motion of particles, and space is (practically) a vacuum, so there’s nothing for the sound to push against.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

### K14 (waves, basic): What does v = fλ mean?

*156 words, 9 formulas. Key points: wave speed = frequency × wavelength; each symbol and unit explained; an example.*

> The equation  
> 
> $$
> v = f\,\lambda
> $$
> 
> tells you how fast a wave travels (its **speed** $v$) in terms of how often the wave repeats (**frequency** $f$) and how far apart the repeats are (**wavelength** $\lambda$).
> 
> - **v (speed)** – distance the wave front moves each second, measured in metres per second (m/s).  
> - **f (frequency)** – number of wave cycles that pass a fixed point each second, measured in hertz (Hz = s⁻¹).  
> - **λ (wavelength)** – distance between two consecutive points that are in the same phase of the wave (e.g., crest to crest), measured in metres (m).
> 
> **Why the formula works**
> 
> 1. Imagine a point on the wave (say a crest) moving forward. In one second it will have completed $f$ full cycles.  
> 2. Each cycle moves the crest forward by one wavelength $\lambda$.  
> 3. So after one second the crest has traveled $f \times \lambda$ metres.  
> 4. By definition, distance travelled per second is the speed $v$. Hence $v = f\lambda$.
> 
> This relation holds for any kind of wave—sound, light, water ripples—provided the medium is uniform so the speed is constant.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

### K15 (light, intermediate): Why is the sky blue?

*193 words, 1 formulas. Key points: sunlight is scattered by air molecules; shorter (blue) wavelengths are scattered much more than red; so blue light reaches us from all directions.*

> The sky looks blue because the atmosphere scatters short‑wavelength (blue) sunlight much more than long‑wavelength (red) sunlight.
> 
> When sunlight enters the atmosphere it meets tiny air molecules.  The light is **scattered** – its direction is changed by tiny collisions with these particles.  For particles much smaller than the light’s wavelength, the scattering intensity follows **Rayleigh’s law**:
> 
> $$
> I \propto \frac{1}{\lambda^{4}}
> $$
> 
> *I* = scattered intensity (how much light is redirected)  
> *λ* = wavelength of the light (distance between successive peaks, measured in nanometres, nm)
> 
> Because the denominator is λ⁴, light with a short wavelength (blue ≈ 450 nm) is scattered about ten times more strongly than light with a long wavelength (red ≈ 650 nm). The scattered blue light reaches our eyes from every direction, so the whole sky appears blue.  
> 
> During sunrise or sunset the sunlight travels through a much thicker layer of air, so even the blue light gets scattered out of the line of sight and the remaining light is dominated by the longer‑wavelength reds and oranges, giving the sky its reddish colour.
> 
> *Scattering* is just a redirection of light; it does not absorb the light, so the total amount of sunlight is conserved, only its direction changes.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

### K16 (light, basic): Why does a straw look bent in a glass of water?

*289 words, 4 formulas. Key points: refraction: light changes speed and direction going from water to air; our eyes assume light travels in straight lines.*

> A straw looks bent because the light that comes from the part of the straw under the water changes direction when it passes from water into air. The water slows the light down, so the light ray is “refracted” (bent) at the water surface, and our eyes trace the ray back in a straight line. The apparent position of the straw is therefore shifted, making it look kinked.
> 
> **Why this happens**
> 
> * **Refraction** – When light travels from one transparent material to another with a different optical density, its speed changes. In water light travels about 1.33 times slower than in air. Because the wavefronts must stay continuous, the ray bends at the interface.  
> * **Snell’s law** – The relationship between the angles of the incoming and outgoing rays is  
> 
>   $$
>   n_1 \sin\theta_1 = n_2 \sin\theta_2
>   $$
> 
>   where $n$ is the index of refraction (a number that tells how much the light slows down), $\theta$ is the angle measured from the normal (a line perpendicular to the surface), and the subscripts 1 and 2 refer to the two media (air and water). Since $n_{\text{water}} > n_{\text{air}}$, the ray bends toward the normal when entering water and away from the normal when leaving it.  
> * **Our brain’s assumption** – Our eyes assume that light travels in straight lines. When the ray leaves the water, we mentally extend the straight line backward into the water. Because the ray was bent at the surface, that backward extension points to a location that is displaced from the straw’s true position, so the straw appears to have a kink at the water surface.
> 
> An everyday picture: imagine a straight stick placed in a swimming pool and looking at it from above. The part of the stick under the water seems shifted toward you, so the stick looks broken at the water line—just like the straw.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

### K17 (electricity, basic): What is the difference between current and voltage?

*163 words, 2 formulas. Key points: current: rate of flow of charge, amperes; voltage: energy given to each coulomb of charge / the push, volts; an analogy, used carefully.*

> Current is the flow of electric charge through a conductor, measured in amperes (A).  
> Voltage is the electric potential difference that pushes that charge to move, measured in volts (V).
> 
> A current is like water flowing through a pipe: the amount of water that passes a point each second is the current. Voltage is like the pressure difference between two points in the pipe; it’s what makes the water (or charge) flow.  
> 
> - **Electric charge**: the basic “stuff” that can move, carried by electrons in a wire.  
> - **Current (I)**: the rate at which charge passes a cross‑section of the wire, $I = \frac{\Delta Q}{\Delta t}$ (coulombs per second = amperes).  
> - **Voltage (V)**: the energy per unit charge that a source provides, $V = \frac{\Delta U}{\Delta Q}$ (joules per coulomb = volts).  
> 
> If you increase the voltage (pressure), more charge is driven through, so the current rises (more water flows). Conversely, a high current can exist with a low voltage if the circuit offers little resistance, just as a wide, low‑friction pipe lets a lot of water flow even with modest pressure.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

### K18 (electricity, intermediate): Why do bulbs get dimmer when you add more in series?

*276 words, 16 formulas. Key points: total resistance goes up; so the current (same through each bulb) goes down; each bulb gets a smaller share of the voltage, so less power.*

> When several identical light bulbs are connected **in series**, the same electric current has to flow through each one, but the total voltage of the battery is shared among them. Because each bulb receives only a part of the total voltage, it dissipates less power and therefore glows more dimly.
> 
> **Why this happens**
> 
> 1. **Series circuit rule** – In a series connection the current $I$ is the same everywhere, while the total voltage $V_{\text{total}}$ is the sum of the voltage drops across each component:  
> 
>    $$
>    V_{\text{total}} = V_1 + V_2 + \dots + V_n
>    $$
> 
>    where $V_i$ is the voltage across bulb $i$.
> 
> 2. **Ohm’s law** – For a bulb (which behaves like a resistor) the voltage drop is $V_i = I R_i$. If the bulbs are identical, each has the same resistance $R$.
> 
> 3. **Voltage division** – With $n$ identical bulbs, the total resistance is $R_{\text{total}} = nR$. The current from the source is  
> 
>    $$
>    I = \frac{V_{\text{total}}}{nR}.
>    $$
> 
>    The voltage across any one bulb is then  
> 
>    $$
>    V_i = I R = \frac{V_{\text{total}}}{n}.
>    $$
> 
>    So each bulb gets only $\frac{1}{n}$ of the supply voltage.
> 
> 4. **Power and brightness** – The electrical power turned into light in a bulb is $P = V_i I = I^2 R$. Substituting the current above gives  
> 
>    $$
>    P = \frac{V_{\text{total}}^{\,2}}{n^2 R}.
>    $$
> 
>    Compared with a single bulb ($P_{\text{single}} = V_{\text{total}}^{\,2}/R$), the power per bulb is reduced by a factor of $1/n^2$. Less power means the filament heats less and emits less light, so the bulb looks dimmer.
> 
> **Everyday picture**  
> Think of a water pipe that splits into several narrow sections placed end‑to‑end. The same amount of water must flow through each section, but the pressure (analogous to voltage) drops across each one. With more sections, the pressure left for the last section is smaller, so the water comes out more weakly.
> 
> So, adding more bulbs in series spreads the fixed supply voltage over more resistors, lowering the voltage (and thus the power) each bulb receives, which makes them all dimmer.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

### K19 (electricity, advanced): Does Ohm's law always hold?

*158 words, 9 formulas. Key points: V = IR with constant R only for ohmic conductors at constant temperature; a filament lamp's resistance rises as it heats; diodes are not ohmic.*

> Ohm’s law ($V=IR$) is **not** a universal rule; it works only for materials that behave *linearly* over the range of voltages and currents you apply.
> 
> * **Linear (ohmic) conductors** – metals like copper or aluminium at a constant temperature – have a resistance $R$ that stays the same no matter how much voltage you put across them, so $V$ and $I$ are proportional.
> * **Non‑ohmic devices** – diodes, transistors, filament lamps, electrolytes, thermistors, etc. – change their resistance with voltage, current, temperature, or other conditions. For them $V$ is not simply proportional to $I$, so Ohm’s law in its simple form fails.
> * Even a good metal can deviate if it gets hot: as temperature rises its resistivity increases, so $R$ changes and the $V$‑$I$ line bends.
> * At very high frequencies or in magnetic fields, additional effects (inductance, capacitance, Hall effect) modify the relationship.
> 
> So Ohm’s law is a useful approximation for many everyday circuits, but it only holds when the material’s resistance stays constant under the given conditions.
> 
> *Want a worked example, a simpler version, or a practice question?*

Judgement: _to be read_

### K20 (gravity, advanced): Why don't satellites need fuel to stay in orbit?

*256 words, 0 formulas. Key points: gravity pulls them towards Earth, providing the centripetal force; their sideways speed keeps them missing Earth as they fall; almost no air resistance high up, so nothing slows them.*

> Satellites stay in orbit because they are constantly falling toward Earth **and** moving sideways fast enough that the ground curves away beneath them. In the vacuum of space there is essentially no air resistance, so nothing slows them down, and no thrust is required to keep that motion going.
> 
> * **Gravity** pulls the satellite toward Earth, giving it an acceleration of about 9.8 m/s² near the surface and a little less higher up.  
> * **Inertia** (the tendency of an object to keep moving at a constant speed in a straight line) makes the satellite want to travel straight ahead.  
> * When the satellite’s sideways speed is just right for its altitude, the curve of its straight‑line path matches the curvature of Earth’s surface. The result is a closed, repeating path – an orbit.
> 
> Because space is a near‑perfect vacuum, there is virtually no drag force to remove the satellite’s kinetic energy. Without a force to change its speed, the satellite’s orbital velocity stays constant, so it can keep circling forever without using fuel. (In reality, tiny forces such as atmospheric drag at very low altitudes, solar radiation pressure, or gravitational pulls from the Moon and Sun do cause slow decay, which is why some satellites eventually need occasional re‑boosts.)
> 
> **Key terms**  
> * **Orbit** – the curved path an object follows when it is falling toward a planet but has enough sideways speed to miss it.  
> * **Inertia** – the property of matter that resists changes in its motion.  
> * **Vacuum** – a region with extremely low particle density, so there is essentially no air resistance.
> 
> Want a worked example, a simpler version, or a practice question?

Judgement: _to be read_

