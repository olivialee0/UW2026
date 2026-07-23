// prototype: multi output port channles
module designs (
    input logic clk,
    input logic rst,
    output logic [7:0] data_out [4]
);

    always_ff @(posedge clk) begin
        if (rst) begin
            data_out[0] <= 8'd0;
            data_out[1] <= 8'd10;
            data_out[2] <= 8'd20;
            data_out[3] <= 8'd30;
        end
        else begin
            data_out[0] <= data_out[0] + 1;
            data_out[1] <= data_out[1] + 1;
            data_out[2] <= data_out[2] + 1;
            data_out[3] <= data_out[3] + 1;
        end
    end

endmodule