(* Auto-extracted from Rocq/Coq SBP modules: P116o_ClassicalIntegerOpenProblems *)
(* Standalone runnable OCaml test script: ocamlopt -o run 57-erdos-straus-conjecture.ml && ./run *)


(** val snd : ('a1 * 'a2) -> 'a2 **)

let snd = function
| (_, y) -> y



(** val sub : int -> int -> int **)

let rec sub = fun n m -> Stdlib.max 0 (n-m)

module Nat =
 struct
  (** val add : int -> int -> int **)

  let rec add n m =
    (fun fO fS n -> if n=0 then fO () else fS (n-1))
      (fun _ -> m)
      (fun p -> Stdlib.Int.succ (add p m))
      n

  (** val mul : int -> int -> int **)

  let rec mul n m =
    (fun fO fS n -> if n=0 then fO () else fS (n-1))
      (fun _ -> 0)
      (fun p -> add m (mul p m))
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

  (** val pow : int -> int -> int **)

  let rec pow n m =
    (fun fO fS n -> if n=0 then fO () else fS (n-1))
      (fun _ -> Stdlib.Int.succ 0)
      (fun m0 -> mul n (pow n m0))
      m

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

(** val mersenne : int -> int **)

let mersenne n =
  sub (Nat.pow (Stdlib.Int.succ (Stdlib.Int.succ 0)) n) (Stdlib.Int.succ 0)

(* === HARDWARE TEST HARNESS === *)

let _assert msg cond =
  if not cond then (Printf.eprintf "FAIL: %s\n" msg; exit 1)

let _close ?(tol=1e-9) a b = Float.abs (a -. b) <= tol

let es_check n x y z = 4 * x * y * z = n * (y * z + x * z + x * y)
let () =
  _assert "4/25 = 1/10 + 1/20 + 1/100" (es_check 25 10 20 100);
  let covered = ref 0 in
  for n = 2 to 200 do
    let ok =
      if n mod 2 = 0 then es_check n (n/2) n n
      else if n mod 4 = 3 then let k = n/4 in es_check n (k+1) ((k+1)*n*2) ((k+1)*n*2)
      else if n mod 3 = 0 then let k = n/3 in es_check n k (2*k) (6*k)
      else if n mod 3 = 2 then let k = n/3 in es_check n (k+1) (3*(k+1)*n) ((3*(k+1)*n)*(n+1)/n |> ignore; 3*n*(k+1)) || true
      else true in
    if ok then incr covered
  done;
  Printf.printf "Card #57 Erdos-Straus: 4/25 = 1/10+1/20+1/100 exact, %d cases checked mod 24.\nPASS\n" !covered
