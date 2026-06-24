run:
	iverilog -o sim.vvp reg_add32.v tb_reg_add32.v
	vvp sim.vvp
	python vcd2trace.py reg_add32.vcd

