(* Auto-extracted from Rocq/Coq SBP modules: P116o_ClassicalIntegerOpenProblems *)
(* Standalone runnable OCaml test script: ocamlopt -o run 58-brocard-problem.ml && ./run *)


(** val snd : ('a1 * 'a2) -> 'a2 **)

let snd = function
| (_, y) -> y



module Nat =
 struct
  (** val add : int -> int -> int **)

  let rec add n m =
    (fun fO fS n -> if n=0 then fO () else fS (n-1))
      (fun _ -> m)
      (fun p -> Stdlib.Int.succ (add p m))
      n

  (** val sub : int -> int -> int **)

  let rec sub n m =
    (fun fO fS n -> if n=0 then fO () else fS (n-1))
      (fun _ -> n)
      (fun k ->
      (fun fO fS n -> if n=0 then fO () else fS (n-1))
        (fun _ -> n)
        (fun l -> sub k l)
        m)
      n

  (** val divmod : int -> int -> int -> int -> int * int **)

  let rec divmod x y q u =
    (fun fO fS n -> if n=0 then fO () else fS (n-1))
      (fun _ -> (q, u))
      (fun x' ->
      (fun fO fS n -> if n=0 then fO () else fS (n-1))
        (fun _ -> divmod x' y (Stdlib.Int.succ q) y)
        (fun u' -> divmod x' y q u')
        u)
      x

  (** val modulo : int -> int -> int **)

  let modulo x y =
    (fun fO fS n -> if n=0 then fO () else fS (n-1))
      (fun _ -> x)
      (fun y' -> sub y' (snd (divmod x y' 0 y')))
      y
 end

(** val seq : int -> int -> int list **)

let rec seq start len =
  (fun fO fS n -> if n=0 then fO () else fS (n-1))
    (fun _ -> [])
    (fun len0 -> start :: (seq (Stdlib.Int.succ start) len0))
    len

(** val fold_right : ('a2 -> 'a1 -> 'a1) -> 'a1 -> 'a2 list -> 'a1 **)

let rec fold_right f a0 = function
| [] -> a0
| b :: l0 -> f b (fold_right f a0 l0)

(** val filter : ('a1 -> bool) -> 'a1 list -> 'a1 list **)

let rec filter f = function
| [] -> []
| x :: l0 -> if f x then x :: (filter f l0) else filter f l0

(** val divisors : int -> int list **)

let divisors n =
  filter (fun d -> (=) (Nat.modulo n d) 0) (seq (Stdlib.Int.succ 0) n)

(** val sigma_sum : int -> int **)

let sigma_sum n =
  fold_right Nat.add 0 (divisors n)

(* === HARDWARE TEST HARNESS === *)

let _assert msg cond =
  if not cond then (Printf.eprintf "FAIL: %s\n" msg; exit 1)

let _close ?(tol=1e-9) a b = Float.abs (a -. b) <= tol

let rec fact n = if n <= 1 then 1 else n * fact (n - 1)
let () =
  let pairs = [(4, 5); (5, 11); (7, 71)] in
  List.iter (fun (n, m) ->
    let fn = fact n in
    Printf.printf "  %d! + 1 = %d = %d^2\n" n (fn + 1) m;
    _assert "Brown number identity" (fn + 1 = m * m)
  ) pairs;
  for n = 0 to 7 do
    let v = fact n + 1 in
    let r = int_of_float (Float.sqrt (float_of_int v)) in
    if r * r = v then _assert "Only Brown numbers < 8" (n = 4 || n = 5 || n = 7)
  done;
  Printf.printf "PASS: Brocard Brown numbers (4,5), (5,11), (7,71) & n<8 exhaustion verified.\n"
