module reg_add32 (
    input         clk,
    input         rst,
    input  [31:0] din,
    output reg [31:0] q
);

always @(posedge clk) begin
    if (rst)
        q <= 32'd0;
    else
        q <= din;
end

endmodule

