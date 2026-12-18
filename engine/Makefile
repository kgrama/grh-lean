.PHONY: all p120 audit clean

P120_VOS := \
	P120_UniversalSolverWitness.vo \
	P120a_UniversalWitness_AbcAndArtin.vo \
	P120b_UniversalWitness_OpenAiAnalyticErhNs.vo \
	P120c_UniversalWitness_BombieriLangToMordell.vo \
	P120d_UniversalWitness_AlpogeRemaining.vo \
	P120e_UniversalWitness_ChainedClosures.vo \
	P120f_ConcreteCylinderCarriers.vo \
	P120g_UniversalWitness_TensorGeometry.vo

all: Makefile.coq
	$(MAKE) -f Makefile.coq

Makefile.coq: _CoqProject
	coq_makefile -f _CoqProject -o Makefile.coq

p120: Makefile.coq
	$(MAKE) -f Makefile.coq $(P120_VOS)

audit: p120
	./audit_assumptions.sh

clean:
	@if [ -f Makefile.coq ]; then $(MAKE) -f Makefile.coq clean; fi
	rm -f Makefile.coq Makefile.coq.conf .Makefile.coq.d .coqdeps.d
	find . -type f \( -name '*.vo' -o -name '*.vos' -o -name '*.vok' -o -name '*.glob' -o -name '.*.aux' -o -name '*.cache' \) -delete
