(* Auto-extracted from Rocq/Coq SBP modules: P116o_ClassicalIntegerOpenProblems, P02b_PrimePositionCylinder *)
(* Standalone runnable OCaml test script: ocamlopt -o run 59-mersenne-primes.ml && ./run *)


(** val negb : bool -> bool **)

let negb = function
| true -> false
| false -> true

(** val snd : ('a1 * 'a2) -> 'a2 **)

let snd = function
| (_, y) -> y

(** val mul : int -> int -> int **)

let rec mul = ( * )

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

  (** val ltb : int -> int -> bool **)

  let ltb n m =
    (<=) (Stdlib.Int.succ n) m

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

(** val has_divisor_from : int -> int -> int -> bool **)

let rec has_divisor_from d fuel n =
  (fun fO fS n -> if n=0 then fO () else fS (n-1))
    (fun _ -> false)
    (fun f ->
    if Nat.ltb n (mul d d)
    then false
    else if (=) (Nat.modulo n d) 0
         then true
         else has_divisor_from (Stdlib.Int.succ d) f n)
    fuel

(** val is_prime_b : int -> bool **)

let is_prime_b n =
  if Nat.ltb n (Stdlib.Int.succ (Stdlib.Int.succ 0))
  then false
  else negb (has_divisor_from (Stdlib.Int.succ (Stdlib.Int.succ 0)) n n)

(** val mersenne : int -> int **)

let mersenne n =
  sub (Nat.pow (Stdlib.Int.succ (Stdlib.Int.succ 0)) n) (Stdlib.Int.succ 0)

(* === HARDWARE TEST HARNESS === *)

let _assert msg cond =
  if not cond then (Printf.eprintf "FAIL: %s\n" msg; exit 1)

let _close ?(tol=1e-9) a b = Float.abs (a -. b) <= tol

let () =
  List.iter (fun p ->
    let mp = mersenne p in
    Printf.printf "  M_%d = %d (prime=%b)\n" p mp (is_prime_b mp);
    _assert "M_p prime for p in {2,3,5,7}" (is_prime_b mp)
  ) [2; 3; 5; 7];
  let m11 = mersenne 11 in
  Printf.printf "  M_11 = %d = 23 * 89 (prime=%b)\n" m11 (is_prime_b m11);
  _assert "M_11 composite" (m11 = 2047 && m11 = 23 * 89 && not (is_prime_b m11));
  Printf.printf "PASS: Mersenne primes M_2..M_7 & M_11=23*89 verified.\n"
