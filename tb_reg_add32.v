`timescale 1ns/1ps

module tb_reg_add32;

reg         clk;
reg         rst;
reg  [31:0] din;
wire [31:0] q;

reg_add32 dut (
    .clk(clk),
    .rst(rst),
    .din(din),
    .q(q)
);

// 10 ns clock period
initial begin
    clk = 0;
    forever #5 clk = ~clk;
end

initial begin
    // Generate VCD file
    $dumpfile("reg_add32.vcd");
    $dumpvars(0, tb_reg_add32);

    repeat (3) @(negedge clk);

    rst = 1;
    din = 0;

    // Hold reset for 3 clock cycles
    repeat (3) @(negedge clk);

    rst = 0;

    // Apply values, one per cycle
    @(negedge clk) din = 32'b00001;
    @(negedge clk) din = 32'b00101;
    @(negedge clk) din = 32'b01010;
    @(negedge clk) din = 32'b11100;
    @(negedge clk) din = 32'hFFFFFFFF;
    @(negedge clk) din = 32'd0;

    repeat (3) @(negedge clk);

    $finish;
end

// // Optional console output
// always @(posedge clk) begin
//     $display("%0t rst=%b din=%0d q=%0d",
//              $time, rst, din, q);
// end

endmodule

